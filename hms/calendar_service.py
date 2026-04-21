from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
import os
import pickle

SCOPES = ['https://www.googleapis.com/auth/calendar']
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def get_calendar_service():
    creds = None
    token_path = os.path.join(BASE_DIR, 'token.pickle')
    credentials_path = os.path.join(BASE_DIR, 'credentials.json')

    # Load existing token
    if os.path.exists(token_path):
        with open(token_path, 'rb') as token:
            creds = pickle.load(token)

    # If no valid credentials, login
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                credentials_path, SCOPES)
            creds = flow.run_local_server(port=0)

        # Save token for next time
        with open(token_path, 'wb') as token:
            pickle.dump(creds, token)

    return build('calendar', 'v3', credentials=creds)


def create_calendar_event(service, summary, date, start_time, end_time, attendee_email):
    event = {
        'summary': summary,
        'start': {
            'dateTime': f"{date}T{start_time}:00",
            'timeZone': 'Asia/Kolkata',
        },
        'end': {
            'dateTime': f"{date}T{end_time}:00",
            'timeZone': 'Asia/Kolkata',
        },
        'attendees': [
            {'email': attendee_email},
        ],
    }

    event = service.events().insert(
        calendarId='primary',
        body=event,
        sendUpdates='all'
    ).execute()

    return event.get('htmlLink')