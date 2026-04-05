NB: sensordata means
 ```json
{
    "residence_id": : "str", //(A1/A2/A3),
    "temperature":  : 0,     // int cº
    "humidity":     : 0,     // int %
    "gas":          : 0,     // float CO2
    "smoke":        : 0,     // float CO2
}
```
**POST api/sensors/** > for sending data
request body :  
**GET api/data/*(A1/A2/A3)*** > for getting latest data

**api/sensor-history/<str:residence_id>''/<int:time>/** to get history of sensor
[Click on this line](#3)
```
{
    "residence_id": : "str(A1/A2/A3)",
    "temperature":  : "int cº",
    "humidity":     : "int %",
    "gas":          : "float CO2",
    "smoke":        : "float CO2 (=gas)"
}
api/<device:device>/on/<str:residence_id>/
api/<device:device>/off/<str:residence_id>/
api/<device:device>/status/<str:residence_id>/
api/all/status/<str:residence_id>/