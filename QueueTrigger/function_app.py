import azure.functions as func
import datetime
import json
import logging

app = func.FunctionApp()


@app.queue_trigger(
        arg_name="azqueue", 
        queue_name="aniketqueue",
        connection="AzureWebJobsStorage") 

def aniket_queue_trigger(azqueue: func.QueueMessage):
    msg = azqueue.get_body().decode('utf-8')
    logging.info('\n\n\nPython Queue trigger processed a message: %s',
                msg)


@app.route(route="send", auth_level=func.AuthLevel.ANONYMOUS)
@app.queue_output(
    arg_name="msg",
    queue_name="aniketqueue",
    connection="AzureWebJobsStorage"
)
def aniket_Http_trigger(req: func.HttpRequest,msg:func.Out[func.QueueMessage]) -> func.HttpResponse:
     
     input = req.get_json() # returns json body as dictionary

    #  msg.set(input["msg"])
     msg.set(input.get("msg"))
     return func.HttpResponse("msg sent to queue")

   