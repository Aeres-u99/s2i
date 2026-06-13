# s2i

Turn a simple JSON schedule into a recurring iCalendar (`.ics`) file that can be imported into Google Calendar, Outlook, Apple Calendar, Nextcloud, CalDAV servers, and mobile devices.

## Why?

I wanted a way to:

* Block time on my calendar for recurring activities.
* Receive notifications on my phone for important routines.
* Visualize my week and identify free time.
* Keep my schedule under version control.
* Generate calendar events from a human-editable file instead of manually creating recurring events in a calendar application.

Most calendar applications make recurring schedules easy to create once, but painful to maintain at scale. If your schedule changes frequently, editing a JSON file is often faster than clicking through calendar dialogs.

## Features

* Generate recurring weekly calendar events from JSON.
* Human-readable schedule format.
* Supports multiple recurring events.
* Supports overnight events (for example, sleep from 23:00 to 06:00).
* Produces standard `.ics` files compatible with most calendar applications.
* Easy to version-control and automate.

## Example Use Cases

### Personal Development

Block time for:

* Study
* Reading
* Exercise
* Deep work
* Meditation
* Language learning

### Work

Reserve recurring slots for:

* Team meetings
* Focus time
* On-call handovers
* Maintenance windows

### Life Management

Track:

* Household chores
* Gym sessions
* Family time
* Meal preparation
* Sleep schedules

## Schedule Format

Example:

```json
[
  {
    "Name": "Study / Practice",
    "start_time": "21:00",
    "end_time": "22:00",
    "byday": "MO, TU, WE, TH, FR"
  },
  {
    "Name": "Gym",
    "start_time": "17:30",
    "end_time": "19:30",
    "byday": "MO, TU, WE, TH, FR"
  },
  {
    "Name": "Deep Work",
    "start_time": "10:00",
    "end_time": "14:00",
    "byday": "SA, SU"
  }
]
```

### Fields

| Field      | Description                             |
| ---------- | --------------------------------------- |
| Name       | Event title shown in the calendar       |
| start_time | Start time in HH:MM format              |
| end_time   | End time in HH:MM format                |
| byday      | Comma-separated list of recurrence days |

### Supported Days

| Day       | Value |
| --------- | ----- |
| Monday    | MO    |
| Tuesday   | TU    |
| Wednesday | WE    |
| Thursday  | TH    |
| Friday    | FR    |
| Saturday  | SA    |
| Sunday    | SU    |

## Installation

```bash
pip install ics==0.7.3
```

Clone the repository:

```bash
git clone <repository-url>
cd s2i
```

## Usage

Generate a calendar file:

```bash
python s2i.py \
    --input schedule.json \
    --output schedule.ics
```

Short form:

```bash
python s2i.py \
    -i schedule.json \
    -o schedule.ics
```

## Importing the Calendar

### Google Calendar

1. Open Google Calendar.
2. Click Settings.
3. Select Import & Export.
4. Import the generated `.ics` file.

### Android

Import the generated `.ics` file into your preferred calendar application or CalDAV service.

### Apple Calendar

1. Open Calendar.
2. File → Import.
3. Select the generated `.ics` file.

### Outlook

1. Open Outlook.
2. Import Calendar.
3. Select the generated `.ics` file.

## Example Workflow

1. Edit `schedule.json`.
2. Generate the calendar:

```bash
python s2i.py -i schedule.json -o schedule.ics
```

3. Import or sync the calendar.
4. Receive reminders and notifications on your devices.
5. Update the JSON file whenever your schedule changes.
6. Regenerate and re-import.

## Philosophy

Calendars are often treated as productivity tools.

This project treats them as capacity management tools.

The goal is not to schedule every minute of your life. The goal is to reserve time for the things that matter, make commitments visible, and reduce the friction involved in maintaining recurring schedules.

A schedule stored as data can be:

* Reviewed.
* Version-controlled.
* Shared.
* Automated.
* Regenerated.

The calendar becomes an output, not the source of truth.

## TODO

- [ ] Timezone to parameter
- [ ] Better ways than just byday or support for different frequency
- [ ] Reject more features as I want it simple!

## License

MIT

### Disclaimer
Part of the code and README, other than TODO was generated using LLM, because I was lazy.
