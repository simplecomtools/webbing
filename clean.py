def get_service_account():
    xml_payload = f"""
        <soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" xmlns:wws="http://wws.iamwebbing.com/">
           <soapenv:Header>
              <wws:Credentials>
                 <wws:Username>xxx</wws:Username>
                 <wws:Password>xxx</wws:Password>
                 <wws:WSKey>xxx</wws:WSKey>
              </wws:Credentials>
           </soapenv:Header>
           <soapenv:Body>
              <wws:SendSMS>
                 <wws:SendSMSRequest>
                    <wws:ICCID>898523502240104275</wws:ICCID>
                    <wws:Text>TESTING</wws:Text>
                 </wws:SendSMSRequest>
              </wws:SendSMS>
           </soapenv:Body>
        </soapenv:Envelope>    
    """
    response = requests.post(urlservice, data=xml_payload, headers=headers)
    print('test')
    print(response.status_code)
    print(response.text)
    # Check the response status code
    if response.status_code == 200:
        # Parse the response XML (you might need a library like lxml or xml.etree.ElementTree)
        print("Request successful!")

