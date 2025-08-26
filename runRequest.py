import json
import requests  # Assuming you're using the 'requests' library
import xml.etree.ElementTree as ET
import xml.dom.minidom
from datetime import datetime

# Method 1: Simple way with default format
current_datetime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
print(current_datetime)  # Output example: 2025-03-29 12:34:56




def pretty_print_xml(xml_string):
    """Pretty prints an XML string."""
    try:
        root = ET.fromstring(xml_string)
        xml_str = ET.tostring(root, encoding='unicode')
        reparsed = xml.dom.minidom.parseString(xml_str)
        return reparsed.toprettyxml(indent="  ")
    except Exception as e:
        return f"Error: {e}"



# Your SOAP endpoint URL
url = "https://wws.iamwebbing.com/devices/Devices.asmx?WSDL"
# urlservice = "https://wws.iamwebbing.com/services/Services.asmx?WSDL"
urlservice = "https://wws.iamwebbing.com/service/services.asmx?WSDL"

# Set the headers
headers = {
    "Content-Type": "text/xml; charset=utf-8"
    # "SOAPAction": "your-soap-action"  # If required by the service
}

def get_service_account():
    xml_payload = f"""
        <soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" xmlns:wws="http://wws.iamwebbing.com/">
           <soapenv:Header>
              <wws:Credentials>
                 <wws:Username>simplecom_api</wws:Username>
                 <wws:Password>sKp7RFrKXPzP</wws:Password>
                 <wws:WSKey>EwdSHpVBDpbIpWfUf3HOljO+eJA=</wws:WSKey>
              </wws:Credentials>
           </soapenv:Header>
           <soapenv:Body>
              <wws:SendSMS>
                 <wws:SendSMSRequest>
                    <wws:ICCID>89852350224040104275</wws:ICCID>
                    <wws:Text>Phone off test {current_datetime} Ignore if received BWC</wws:Text>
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
        # print(response.content)  # Print the raw XML response
        xml_response = response.text
        # print(xml_string)  # Print the raw XML response
        # Parse the XML string into a DOM object
        pretty_xml = pretty_print_xml(xml_response)
        print(pretty_xml)



def get_routers_branch(accountID):
    router_list = []
    imei_list = []
    xml_payload1 = f"""
        <soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" xmlns:wws="http://wws.iamwebbing.com/">
           <soapenv:Header>
              <wws:Credentials>
                 <!--Optional:-->
                 <wws:Username>simplecom_api</wws:Username>
                 <!--Optional:-->
                 <wws:Password>sKp7RFrKXPzP</wws:Password>
                 <!--Optional:-->
                 <wws:WSKey>EwdSHpVBDpbIpWfUf3HOljO+eJA=</wws:WSKey>
              </wws:Credentials>
           </soapenv:Header>
           <soapenv:Body>
              <wws:GetServiceDevices>
                 <!--Optional:-->
                 <wws:GetServiceDevicesRequest>
                    <!--Optional:-->
                    <wws:BranchID>55312</wws:BranchID>
                    <wws:PaginationRequest>
                       <!--Optional:-->
                       <wws:PageSize>1000</wws:PageSize>
                       <!--Optional:-->
                       <wws:PageNumber>1</wws:PageNumber>
                    </wws:PaginationRequest>
                 </wws:GetServiceDevicesRequest>
              </wws:GetServiceDevices>
           </soapenv:Body>
        </soapenv:Envelope>      
    """
    #accountID = "55312"
    response = requests.post(url, data=xml_payload1, headers=headers)
    print(response.text)
    # Check the response status code
    if response.status_code == 200:
        # Parse the response XML (you might need a library like lxml or xml.etree.ElementTree)
        print("Request successful!")
        # print(response.content)  # Print the raw XML response
        xml_response = response.text
        # print(xml_string)  # Print the raw XML response
        # Parse the XML string into a DOM object
        pretty_xml = pretty_print_xml(xml_response)
        print(pretty_xml)

get_service_account()
#get_routers_branch("55312")
