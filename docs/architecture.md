# System Architecture

## Smart Institute Attendance System

```mermaid
flowchart TD
    A[Student] --> B[Phone Number]
    B --> C{Approved Network?}

    C -->|No| D[Reject Attendance]
    C -->|Yes| E[Registered Student?]

    E -->|No| F[Reject Attendance]
    E -->|Yes| G{Already Marked Today?}

    G -->|Yes| H[Already Marked]
    G -->|No| I[Save Attendance]

    I --> J[(SQLite Database)]
    J --> K[Admin Dashboard]
```

## Technology Stack

```mermaid
flowchart LR
    A[Browser] --> B[Flask Application]
    B --> C[Python]
    C --> D[(SQLite Database)]
    B --> E[Network/IP Validation]
    B --> F[HTML/CSS]
```

## Current Request Flow

1. Student opens the attendance application.
2. Student enters the registered phone number.
3. The application checks the client's network/IP.
4. The application checks whether the phone number is registered.
5. The application checks whether attendance was already marked today.
6. If all checks pass, attendance is stored in SQLite.
7. The admin dashboard displays attendance records.

## Current Validation Rules

- Phone number must be registered.
- Attendance is restricted by the configured network/IP allow-list.
- A student cannot mark attendance more than once per day.
- The current database contains dummy data only.

## Important Network Note

The application does not rely on a browser-reported Wi-Fi SSID. A browser should not be treated as a trustworthy source for the connected Wi-Fi name.

For a real institute deployment, network restriction should use infrastructure controlled by the institute.
