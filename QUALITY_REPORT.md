# Engineering Quality Report — WhatsApp Sender + Bundled Python Projects

## Archive audit
The archive name suggests a Twilio WhatsApp sender, but it also contains three independent projects: Library Management System, Number Pattern Toolkit and Personal Expense Tracker. All four have been retained and reviewed.

The archive contained generated `__pycache__` bytecode; it has been removed. No live `.env` file or actual credentials were present. `.env.example` contained placeholders.

## WhatsApp sender improvements
- Moved Twilio credentials to project-local `.env` configuration.
- Removed import-time network side effects; importing modules never sends a message.
- Added sender/recipient format and message-body validation.
- Added CLI message and recipient overrides.
- Made dry-run the default; it only needs sender/recipient addresses. Twilio account credentials are required only when the explicit `--send` flag is supplied.
- Added concise success/error reporting and clarified that Message SID is not proof of delivery.

## Library Management System
- Hardened Book model and JSON record validation.
- Rejects duplicate IDs in persisted data.
- Added package-safe imports and atomic persistence.
- Added rollback of in-memory changes if a save fails.
- Retained the original source files under `legacy/`.

## Number Pattern Toolkit
- Centralized strict integer validation (rejects bools and floats).
- Preserved existing utility/pattern APIs and return-value style.
- Corrected handling of negative numbers for reverse and digit count.
- Added consistent pattern size validation and package-safe imports.
- Retained original implementation under `legacy/`.

## Personal Expense Tracker
- Rejects NaN, infinity, booleans, zero and negative amounts.
- Validates names/categories and expense IDs; detects duplicate IDs in stored data.
- Keeps original list-format migration.
- Uses atomic JSON writes with `allow_nan=False`.
- Rolls back in-memory changes if persistence fails.
- Returns defensive copies from listing/search methods.
- Retained original implementation and sample legacy data.

## Verification
- Python syntax compilation passed for maintained sources.
- 12 automated tests cover Twilio payload validation using a fake client, dry-run CLI behavior, library CRUD/persistence and rollback, number utilities/patterns, expense CRUD/migration/validation and rollback.
- CLI help and the three local project entry points were exercised.
- No real WhatsApp message was sent.
- ZIP integrity and clean-extraction tests are run before delivery.

## Not verified / limitations
- Twilio SDK was not installed in the packaging runtime, and no live Twilio credentials/provider request were supplied. Live WhatsApp delivery is therefore not verified.
- Twilio Sandbox enrollment, production sender approval, recipient opt-in, template approval and current account-specific limits must be checked in the user's Twilio Console.
- JSON persistence is suitable for local learning projects, not concurrent multi-user workloads. It has no database transactions, authentication, encryption-at-rest or audit log.
- The expense tracker displays INR in its CLI; the data model stores numeric amounts without a currency field. Do not mix currencies in one dataset.
