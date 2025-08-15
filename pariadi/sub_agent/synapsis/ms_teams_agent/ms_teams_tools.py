from msgraph import GraphServiceClient
from msgraph.generated.users.item.events.events_request_builder import EventsRequestBuilder
from kiota_abstractions.base_request_configuration import RequestConfiguration
from azure.identity import DeviceCodeCredential

from dotenv import load_dotenv
import os

# ENV_FILE = ".env"
ENV_FILE = "../../../../.env"
load_dotenv(ENV_FILE)

import asyncio

class MsTeamsTools():
    def __init__(self):
        self.scopes = ['User.Read','Calendars.ReadBasic','Calendars.Read','Calendars.ReadWrite']
        self.tenant_id = os.getenv("MS_TENANT_ID")
        self.client_id = os.getenv("MS_CLIENT_ID")
        self.credential = DeviceCodeCredential(
            tenant_id=self.tenant_id,
            client_id=self.client_id,
        )
        self.graph_client = GraphServiceClient(self.credential, self.scopes)

    async def get_calendar(self):
        query_params = EventsRequestBuilder.EventsRequestBuilderGetQueryParameters(
            select = ["subject","body","bodyPreview","organizer","attendees","start","end","location"],
        )

        request_configuration = RequestConfiguration(
            query_parameters = query_params,
        )

        calendar_list = []

        result = await self.graph_client.me.events.get(request_configuration = request_configuration)
        calendars = result.value

        for calendar in calendars:
            calendar_data = {
                'id': calendar.id,
                'subject': calendar.subject,
                'timezone': calendar.start.time_zone,
                'start': calendar.start.date_time,
                'end': calendar.end.date_time
            }
            calendar_list.append(calendar_data)

        # get next page
        for i in range(10):
            if result.odata_next_link is None:
                break
            if result.value is None:
                break
            if len(result.value) == 0:
                break

            result = await self.graph_client.me.events.with_url(result.odata_next_link).get(request_configuration = request_configuration)
            for calendar in result.value:
                calendar_data = {
                    'id': calendar.id,
                    'subject': calendar.subject,
                    'timezone': calendar.start.time_zone,
                    'start': calendar.start.date_time,
                    'end': calendar.end.date_time
                }
                calendar_list.append(calendar_data)

        return calendar_list

if __name__ == "__main__":
    ms_teams = MsTeamsTools()
    # calendars = asyncio.run(ms_teams.get_calendar())
    # print(calendars)

