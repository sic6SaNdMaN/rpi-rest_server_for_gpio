#!/usr/bin/env python3

import RPi.GPIO as GPIO
from flask import Flask, request, make_response
from os import chdir

chdir("/tmp") # because of temp-files created by gpizero/RPi.GPIO/lgpio

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)

chan_list = [17]
GPIO.setup(chan_list, GPIO.OUT, initial=GPIO.LOW)

application = Flask(__name__)

def create_response(message, http_status_code=200):
  resp = make_response(message, http_status_code)
  resp.headers['message'] = message
  return resp

@application.route('/gpio_status', methods=['GET', 'POST'])
def get_gpio_status():
  pin = request.args.get('pin', default=None, type = int)
  if pin == None:
    return create_response("Kein Pin angegeben!", 400)
  elif pin >=2 and pin <= 27:
    try:
      GPIO.input(pin)
    except RuntimeError as ex:
      return create_response(str(ex.args[0]), 400)

    if request.method == 'GET':
      return create_response("HIGH" if GPIO.input(pin) else "LOW")
    else:
      if not request.form and not request.data:
        return create_response("Es muss 'status=HIGH' oder 'status=LOW' als form- oder payload-Daten angegeben werden!", 400)
      elif     (len(request.form) != 1 or not request.form["status"] in ("HIGH", "LOW")) \
           and (request.data not in (b'status=HIGH', b'status=LOW')):
        return create_response("Es wird nur 'status=HIGH' oder 'status=LOW' als form- oder payload-Daten akzeptiert!", 400)
      else:
        status = None
        if request.data:
          if   request.data == b'status=HIGH':
            status = "HIGH"
          elif request.data == b'status=LOW':
            status = "LOW"
        elif request.form:
          if   request.form["status"] == "HIGH":
            status = "HIGH"
          elif request.form["status"] == "LOW":
            status = "LOW"

        if status == None:
          return create_response("Kein gueltiger Status in den Daten enthalten!", 400)

        GPIO.output(pin, GPIO.HIGH if (status == "HIGH") else GPIO.LOW)
        return create_response("HIGH" if GPIO.input(pin) else "LOW")
  else:
    return create_response("Ungueltiger Pin angegeben!")

if __name__ == '__main__':
    application.run(host="0.0.0.0")
    GPIO.cleanup()
