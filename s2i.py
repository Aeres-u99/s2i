#!/bin/env python3

import json
import uuid
import argparse

from datetime import datetime, timedelta
from ics import Calendar, Event
from ics.grammar.parse import ContentLine
from zoneinfo import ZoneInfo

IST = ZoneInfo('Asia/Kolkata')
DAY_MAP = {
    'MO': 0,
    'TU': 1,
    'WE': 2,
    'TH': 3,
    'FR': 4,
    'SA': 5,
    'SU': 6,
}


def parse_args():
    parser = argparse.ArgumentParser(
            description="Generates an ICS Calendar from a JSON Schedule"
            )

    parser.add_argument(
            '-i',
            '--inputfile',
            required=True,
            help='Input Schedule Json'
            )

    parser.add_argument(
            '-o',
            '--outputfile',
            required=True,
            help="Output ICS file"
            )

    return parser.parse_args()

def parse_time(time_str):
    hour, minute = map(int, time_str.split(':'))
    return hour, minute


def next_weekday(day_code):
    today = datetime.now()
    target = DAY_MAP[day_code]

    days_ahead = target - today.weekday()
    if days_ahead < 0:
        days_ahead += 7

    return today.date() + timedelta(days=days_ahead)


def create_event(item):
    first_day = item['byday'].split(',')[0].strip()

    base_date = next_weekday(first_day)

    start_hour, start_minute = parse_time(item['start_time'])
    end_hour, end_minute = parse_time(item['end_time'])

    start_dt = datetime.combine(
        base_date,
        datetime.min.time(),
        tzinfo=IST
    ).replace(
        hour=start_hour,
        minute=start_minute,
        tzinfo=IST
    )

    end_dt = datetime.combine(
        base_date,
        datetime.min.time(),
        tzinfo=IST
    ).replace(
        hour=end_hour,
        minute=end_minute,
        tzinfo=IST
    )

    # Handle overnight events (e.g. Sleep 23:00 -> 06:00)
    if end_dt <= start_dt:
        end_dt += timedelta(days=1)

    event = Event()
    event.uid = str(uuid.uuid4())
    event.name = item['name']
    event.begin = start_dt
    event.end = end_dt

    byday = item['byday'].replace(' ', '')

    event.extra.append(
        ContentLine(
            name='RRULE',
            params={},
            value=f'FREQ=WEEKLY;BYDAY={byday}'
        )
    )

    return event

def main():
    args = parse_args()

    with open(args.inputfile, 'r') as fd:
        schedule = json.load(fd)

    cal = Calendar()

    for item in schedule:
        cal.events.add(create_event(item))

    with open(args.outputfile, 'w') as fd:
        fd.writelines(cal.serialize_iter())

    print(f'Generated {args.outputfile}')

if __name__ == '__main__':
    main()
