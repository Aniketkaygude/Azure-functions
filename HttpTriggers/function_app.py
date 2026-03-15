
import datetime
import azure.functions as func 
import json,logging

app = func.FunctionApp()

@app.route(
        route="greet/{name?}"
        ,auth_level=func.AuthLevel.ANONYMOUS,
        methods=["GET","POST","delete"]
        )

def greet(req:func.HttpRequest)->func.HttpResponse:
    # return func.HttpResponse("hello",status_code=200);
    name = req.route_params.get("name");
    roll = req.params.get("roll")
  
    if not name:
        name = "name is not present"

    if not roll:   
        roll = "roll is not present"

    data={
         "roll":roll
         ,"name":name,
         "Request-type":req.method
     } 
   
    return func.HttpResponse(json.dumps(data))


@app.route(route="body", auth_level=func.AuthLevel.ANONYMOUS) 
def body(req: func.HttpRequest) -> func.HttpResponse:
    try:
        logging.info("Function started")
        jbody = req.get_json()
        header = req.headers.get("Authorization") 
        
        # Manually triggering an error for testing
        if not header:
            raise ValueError("Authorization header is missing!")

        return func.HttpResponse(
            body=json.dumps({
                "body": jbody,
                "header": header 
            }),
            mimetype="application/json",
            status_code=200
        ) 
    
    except ValueError as e:
        # We convert the error 'e' to a string to send it back
        logging.error("Something went wrong")
        return func.HttpResponse(
            body=json.dumps({"error": str(e)}),
            mimetype="application/json",
            status_code=400
        )
      


@app.queue_trigger(arg_name="azqueue", queue_name="aniket",
                               connection="AzureWebJobsStorage") 
def MyQueueTrigger(azqueue: func.QueueMessage):
    logging.info('Python Queue trigger processed a message: %s',
                azqueue.get_body().decode('utf-8'))


@app.route(route="HttpExample")
@app.queue_output(arg_name="msg", queue_name="outqueue", connection="AzureWebJobsStorage")
def HttpExample(req: func.HttpRequest, msg: func.Out [func.QueueMessage]) -> func.HttpResponse:
    logging.info('Python HTTP trigger function processed a request.')