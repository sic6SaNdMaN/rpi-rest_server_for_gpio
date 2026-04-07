# rpi-rest_server_for_gpio
A minimal RESTful server for getting and setting the status of GPIO-pins of a Raspberry Pi.

INSTALLATION:
- clone this repository whereever you want
- copy or link rest_server_for_gpio.py to "/home/pi/scripts/rest_server_for_gpio.py" (or change the parh in rest_server_for_gpio.service to your likings)
- copy or hardlink (! softlinks get deleted, if you ever disable the unit !) rest_server_for_gpio.service to "/etc/systemd/system/rest_server_for_gpio.service"
- enable autostart and immediately start the server with "sudo systemctl enable --now rest_server_for_gpio.service"

CONFIGURATION:
- the server runs on port 5000 - that's flasks default. If you want to change that, you have to configure flask in the Python-script.
- at the moment, only one GPIO-pin (pin number 17) is controlled. You can change the pin in this line "chan_list = [17]"
