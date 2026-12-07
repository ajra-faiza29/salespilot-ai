import asyncio, os, logging
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from agent import run_agent
app=App(token=os.environ['SLACK_BOT_TOKEN'])
@app.event('app_mention')
def handle(event,say,client):
    try:
        text,files=asyncio.run(run_agent(event['text']))
        say(text=text or 'Analysis complete.',thread_ts=event['ts'])
        for file in files: client.files_upload_v2(channel=event['channel'],file=file,thread_ts=event['ts'])
    except Exception:
        logging.exception('Agent request failed'); say(text='Request failed. Check service logs.',thread_ts=event['ts'])
if __name__=='__main__': SocketModeHandler(app,os.environ['SLACK_APP_TOKEN']).start()
