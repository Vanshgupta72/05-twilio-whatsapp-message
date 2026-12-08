import json
import math
import pytest

from src.sender import validate_whatsapp_address, validate_message, send_whatsapp_message
from LIBRARY_MANAGEMENT_SYSTEM.book import Book
from LIBRARY_MANAGEMENT_SYSTEM.library import Library
from NUM_PATTERN_TOOLKIT import number_utils as nums
from NUM_PATTERN_TOOLKIT import patterns
from PERSONAL_EXPENSE_TRACKER.expense_tracker import ExpenseTracker

def test_whatsapp_address_and_message_validation():
    assert validate_whatsapp_address("whatsapp:+919876543210") == "whatsapp:+919876543210"
    with pytest.raises(ValueError):
        validate_whatsapp_address("+919876543210")
    with pytest.raises(ValueError):
        validate_whatsapp_address("whatsapp:+0123456789")
    with pytest.raises(ValueError):
        validate_message("  ")
    with pytest.raises(ValueError):
        validate_message("x" * 1601)

def test_twilio_sender_calls_sdk_once_with_validated_payload():
    class Messages:
        def __init__(self): self.kwargs=None
        def create(self, **kwargs):
            self.kwargs=kwargs
            return type("Message", (), {"sid":"SM_TEST"})()
    class Client:
        def __init__(self): self.messages=Messages()
    client=Client()
    result=send_whatsapp_message(
        client,"whatsapp:+14155238886","whatsapp:+919876543210"," Hello "
    )
    assert result.sid=="SM_TEST"
    assert client.messages.kwargs=={
        "body":"Hello","from_":"whatsapp:+14155238886","to":"whatsapp:+919876543210"
    }

def test_library_crud_persists_and_reloads(tmp_path):
    path=tmp_path/"nested"/"books.json"
    library=Library(path)
    assert library.add_book(Book(101," Python ","Guido"))
    assert not library.add_book(Book(101,"Duplicate","Someone"))
    assert library.issue_book("python")=="success"
    assert library.issue_book("Python")=="already_issued"
    assert Library(path).get_all_books()[0].available is False
    assert library.return_book("PYTHON")=="success"
    assert library.remove_book("Python")
    assert Library(path).get_all_books()==[]

def test_library_rejects_duplicate_ids_and_invalid_book_records(tmp_path):
    path=tmp_path/"books.json"
    path.write_text(json.dumps([
        {"book_id":1,"title":"A","author":"X"},
        {"book_id":1,"title":"B","author":"Y"}
    ]))
    with pytest.raises(ValueError,match="unique"):
        Library(path)
    with pytest.raises(ValueError):
        Book(True,"Title","Author")
    with pytest.raises(ValueError):
        Book.from_dict({"book_id":1,"title":"A","author":"X","is_issued":"false"})

def test_library_restores_in_memory_state_if_save_fails(tmp_path,monkeypatch):
    library=Library(tmp_path/"books.json")
    book=Book(1,"Python","Guido")
    monkeypatch.setattr(library,"save_books",lambda: (_ for _ in ()).throw(OSError("disk full")))
    with pytest.raises(OSError): library.add_book(book)
    assert library.get_all_books()==[]

def test_number_utilities_edge_cases():
    assert nums.check_even_odd(-4)=="Even"
    assert nums.calculate_sum(10)==55
    assert nums.calculate_factorial(0)==1
    assert nums.is_prime(97)
    assert not nums.is_prime(1)
    assert nums.reverse_number(-120)==-21
    assert nums.digit_count(-120)==3
    assert nums.is_armstrong(153)
    assert nums.is_palindrome(1221)
    assert nums.fibonacci(6)==[0,1,1,2,3,5]
    assert nums.calculate_gcd(-12,18)==6
    assert nums.calculate_lcm(-12,18)==36
    assert nums.is_perfect(28)
    with pytest.raises(TypeError): nums.calculate_factorial(4.5)
    with pytest.raises(ValueError): nums.calculate_sum(-1)

def test_patterns_and_validation():
    assert patterns.star_triangle(3)==["*","**","***"]
    assert patterns.diamond(2)==[" *","***"," *"]
    with pytest.raises(ValueError): patterns.square(-1)
    with pytest.raises(TypeError): patterns.star_pyramid(2.5)

def test_expense_tracker_crud_migration_and_summary(tmp_path):
    path=tmp_path/"expenses.json"
    path.write_text(json.dumps([["Tea",20,"Food"],["Bus",15,"Travel"]]))
    tracker=ExpenseTracker(path)
    assert tracker.total_expenses()==35
    assert tracker.category_summary()=={"Food":20,"Travel":15}
    assert tracker.search_by_category("food")[0]["name"]=="Tea"
    added=tracker.add_expense("Book",100,"Education")
    assert added["id"]==3
    assert tracker.update_expense(added["id"],"Notebook",120,"Education")
    assert tracker.delete_expense(1)["name"]=="Tea"
    reloaded=ExpenseTracker(path)
    assert reloaded.total_expenses()==135
    assert len(reloaded.list_expenses())==2

def test_expense_tracker_rejects_nonfinite_and_bad_records(tmp_path):
    with pytest.raises(ValueError): ExpenseTracker._validated_amount(float("nan"))
    with pytest.raises(ValueError): ExpenseTracker._validated_amount(float("inf"))
    with pytest.raises(ValueError): ExpenseTracker._validated_amount(True)
    path=tmp_path/"bad.json"
    path.write_text('[{"id":1,"name":"A","amount":NaN,"category":"Food"}]')
    with pytest.raises(ValueError): ExpenseTracker(path)

def test_expense_tracker_rolls_back_when_save_fails(tmp_path,monkeypatch):
    tracker=ExpenseTracker(tmp_path/"expenses.json")
    monkeypatch.setattr(tracker,"save_expenses",lambda: (_ for _ in ()).throw(OSError("disk full")))
    with pytest.raises(OSError): tracker.add_expense("Tea",20,"Food")
    assert tracker.list_expenses()==[]


def test_whatsapp_cli_dry_run_never_creates_client(monkeypatch, capsys):
    import sys
    from src import main as cli
    monkeypatch.setenv("TWILIO_WHATSAPP_FROM","whatsapp:+14155238886")
    monkeypatch.setenv("TWILIO_WHATSAPP_TO","whatsapp:+919876543210")
    monkeypatch.setattr(sys,"argv",["send_whatsapp.py","--message","Preview only"])
    assert cli.main()==0
    output=capsys.readouterr().out
    assert "DRY RUN" in output
    assert "Preview only" in output
    assert "no WhatsApp message was sent" in output


def test_whatsapp_cli_can_preview_with_flags_without_env(monkeypatch, capsys):
    import sys
    from src import main as cli
    monkeypatch.delenv("TWILIO_WHATSAPP_FROM", raising=False)
    monkeypatch.delenv("TWILIO_WHATSAPP_TO", raising=False)
    monkeypatch.setattr(sys,"argv",[
        "send_whatsapp.py","--from","whatsapp:+14155238886",
        "--to","whatsapp:+919876543210","--message","Flag preview"
    ])
    assert cli.main()==0
    assert "Flag preview" in capsys.readouterr().out



def test_twilio_provider_error_does_not_echo_exception_details(monkeypatch, capsys):
    import sys
    import types
    from src import main as cli

    class Messages:
        def create(self, **kwargs):
            raise RuntimeError("sensitive-provider-response-token")

    class Client:
        def __init__(self, *args):
            self.messages = Messages()

    twilio_module = types.ModuleType("twilio")
    rest_module = types.ModuleType("twilio.rest")
    rest_module.Client = Client
    twilio_module.rest = rest_module
    monkeypatch.setitem(sys.modules, "twilio", twilio_module)
    monkeypatch.setitem(sys.modules, "twilio.rest", rest_module)
    monkeypatch.setenv("TWILIO_ACCOUNT_SID", "AC_test")
    monkeypatch.setenv("TWILIO_AUTH_TOKEN", "test-auth-token")
    monkeypatch.setattr(sys, "argv", [
        "send_whatsapp.py", "--from", "whatsapp:+14155238886",
        "--to", "whatsapp:+919876543210", "--message", "Test", "--send"
    ])
    monkeypatch.setattr("builtins.input", lambda prompt="": "unused")

    assert cli.main() == 1
    output = capsys.readouterr().out
    assert "Twilio request failed (RuntimeError)" in output
    assert "sensitive-provider-response-token" not in output
