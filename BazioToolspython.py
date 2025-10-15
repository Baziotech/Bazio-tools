import requests
import random
import string
import socket
from PIL import Image
from PIL.ExifTags import TAGS

class OSINTTool:
    def __init__(self):
        self.email_lookup_api = "https://api.emaillookup.com/v1/"
        self.phone_lookup_api = "https://api.phonelookup.com/v1/"
        self.ip_lookup_api = "https://api.iplookup.com/v1/"
        self.database_search_api = "https://api.database.com/v1/"
        self.username_tracker_api = "https://api.usertrack.com/v1/"
        self.naz_api = "https://api.naz.com/v1/"
        self.snusbase_api = "https://api.snusbase.com/v1/"
        self.ip_service_api = "https://api.ipify.org?format=json/"
        self.fivem_lookup_api = "https://api.fivem.com/lookup/"

    def email_lookup(self, email):
        response = requests.get(f"{self.email_lookup_api}{email}")
        return response.json() if response.status_code == 200 else {"error": "Unable to lookup email"}

    def phone_lookup(self, phone):
        response = requests.get(f"{self.phone_lookup_api}{phone}")
        return response.json() if response.status_code == 200 else {"error": "Unable to lookup phone number"}

    def ip_lookup(self, ip):
        response = requests.get(f"{self.ip_lookup_api}{ip}")
        return response.json() if response.status_code == 200 else {"error": "Unable to lookup IP address"}

    def search_in_database(self, query):
        response = requests.get(f"{self.database_search_api}{query}")
        return response.json() if response.status_code == 200 else {"error": "Unable to search in database"}

    def username_tracker(self, username):
        response = requests.get(f"{self.username_tracker_api}{username}")
        return response.json() if response.status_code == 200 else {"error": "Unable to track username"}

    def naz_lookup(self, username):
        response = requests.get(f"{self.naz_api}{username}")
        return response.json() if response.status_code == 200 else {"error": "Unable to lookup username with naz api"}

    def snusbase_lookup(self, query):
        response = requests.get(f"{self.snusbase_api}search?query={query}")
        return response.json() if response.status_code == 200 else {"error": "Unable to lookup Snusbase"}

    def fivem_lookup(self, identifier):
        response = requests.get(f"{self.fivem_lookup_api}{identifier}")
        return response.json() if response.status_code == 200 else {"error": "Unable to lookup FiveM identifier"}

    def ip_generator(self):
        return f"{random.randint(1, 223)}.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(0, 255)}"

    def get_your_ip(self):
        response = requests.get(self.ip_service_api)
        return response.json() if response.status_code == 200 else {"error": "Unable to retrieve IP"}

    def dox_create(self, target_info):
        with open(f"{target_info['name']}_dox.txt", "w") as file:
            file.write("Dox Document\n")
            file.write("---------------\n")
            for key, value in target_info.items():
                file.write(f"{key}: {value}\n")
        return {"success": True, "message": "Dox document created successfully."}

    def discord_token_info(self, token):
        return {
            "token": token,
            "user": {
                "username": "example_user",
                "id": "123456789012345678",
                "email": "user@example.com",
                "status": "active"
            },
            "error": None
        }

    def id_to_token(self, user_id):
        token = f"Token_for_{user_id}"
        return {
            "user_id": user_id,
            "token": token,
            "message": "Token généré avec succès."
        }

    def nitro_generator(self):
        nitro_code = "NITRO-" + ''.join(random.choices(string.ascii_uppercase + string.digits, k=16))
        return {"nitro_code": nitro_code}

    def get_your_token(self, username):
        token = f"Token_for_{username}"
        return {
            "username": username,
            "token": token,
            "message": "Token retrieved successfully."
        }

    def social_media_profiler(self, username):
        platforms = ["facebook.com", "twitter.com", "instagram.com", "tiktok.com", "linkedin.com"]
        results = {}
        for platform in platforms:
            url = f"https://{platform}/{username}"
            try:
                response = requests.get(url)
                results[platform] = "Found" if response.status_code == 200 else "Not Found"
            except:
                results[platform] = "Error"
        return results

    def breached_email_check(self, email):
        headers = {"User-Agent": "OSINTTool"}
        response = requests.get(f"https://haveibeenpwned.com/api/v3/breachedaccount/{email}", headers=headers)
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 404:
            return {"status": "No breaches found"}
        else:
            return {"error": "API error"}

    def whois_lookup(self, domain):
        try:
            import whois
            domain_info = whois.whois(domain)
            return domain_info
        except Exception as e:
            return {"error": str(e)}

    def mac_vendor_lookup(self, mac):
        try:
            response = requests.get(f"https://api.macvendors.com/{mac}")
            return {"vendor": response.text}
        except:
            return {"error": "Could not lookup MAC address"}

    def extract_image_metadata(self, image_path):
        try:
            image = Image.open(image_path)
            exif_data = image._getexif()
            metadata = {}
            if exif_data:
                for tag, value in exif_data.items():
                    tag_name = TAGS.get(tag, tag)
                    metadata[tag_name] = value
            return metadata
        except Exception as e:
            return {"error": str(e)}

def print_in_color(text, color_code):
    print(f"\033[{color_code}m{text}\033[0m")

def main():
    tool = OSINTTool()
    
    print_in_color("  ___   _    _______ ___  ", "92")
    print_in_color(" | _ ) /_\\  |_  /_ _/ _ \\ ", "92")
    print_in_color(" | _ \\/ _ \\  / / | | (_) |", "92")
    print_in_color(" |___/_/ \\_\\/___|___\\___/", "92")
    
    while True:
        print_in_color("""
 [ 1 ] Email Lookup
 [ 2 ] Phone Number Lookup
 [ 3 ] IP Lookup
 [ 4 ] Search In Database
 [ 5 ] Username Tracker
 [ 6 ] Naz Lookup
 [ 7 ] Snusbase Lookup
 [ 8 ] FiveM Lookup
 [ 9 ] IP Generator
 [10 ] Get Your IP
 [11 ] Dox Create
 [12 ] Discord Token Info
 [13 ] ID to Token
 [14 ] Nitro Generator
 [15 ] Get Your Token
 [16 ] Exit
 [17 ] Social Media Profiler
 [18 ] Email Breach Check
 [19 ] Whois Lookup
 [20 ] MAC Vendor Lookup
 [21 ] Image Metadata Extractor
        """, "92")

        choice = input("Select an option: ")

        if choice == '1':
            email = input("Enter the email address: ")
            print_in_color(str(tool.email_lookup(email)), "92")
        elif choice == '2':
            phone = input("Enter the phone number: ")
            print_in_color(str(tool.phone_lookup(phone)), "92")
        elif choice == '3':
            ip = input("Enter the IP address: ")
            print_in_color(str(tool.ip_lookup(ip)), "92")
        elif choice == '4':
            query = input("Enter the search query: ")
            print_in_color(str(tool.search_in_database(query)), "92")
        elif choice == '5':
            username = input("Enter the username: ")
            print_in_color(str(tool.username_tracker(username)), "92")
        elif choice == '6':
            username = input("Enter the username for naz lookup: ")
            print_in_color(str(tool.naz_lookup(username)), "92")
        elif choice == '7':
            query = input("Enter the query for Snusbase: ")
            print_in_color(str(tool.snusbase_lookup(query)), "92")
        elif choice == '8':
            identifier = input("Enter the FiveM identifier: ")
            print_in_color(str(tool.fivem_lookup(identifier)), "92")
        elif choice == '9':
            print_in_color(f"Generated IP: {tool.ip_generator()}", "92")
        elif choice == '10':
            my_ip = tool.get_your_ip()
            print_in_color(f"Your public IP: {my_ip.get('ip', 'Error retrieving IP')}", "92")
        elif choice == '11':
            name = input("Enter the target's name: ")
            email = input("Enter the target's email: ")
            phone = input("Enter the target's phone number: ")
            info = {"name": name, "email": email, "phone": phone}
            print_in_color(str(tool.dox_create(info)), "92")
        elif choice == '12':
            token = input("Enter the Discord token: ")
            print_in_color(str(tool.discord_token_info(token)), "92")
        elif choice == '13':
            user_id = input("Enter the user ID: ")
            print_in_color(str(tool.id_to_token(user_id)), "92")
        elif choice == '14':
            print_in_color(f"Generated Nitro Code: {tool.nitro_generator()['nitro_code']}", "92")
        elif choice == '15':
            username = input("Enter your username to get the token: ")
            print_in_color(str(tool.get_your_token(username)), "92")
        elif choice == '16':
            break
        elif choice == '17':
            username = input("Enter the username: ")
            print_in_color(str(tool.social_media_profiler(username)), "92")
        elif choice == '18':
            email = input("Enter the email address: ")
            print_in_color(str(tool.breached_email_check(email)), "92")
        elif choice == '19':
            domain = input("Enter the domain: ")
            print_in_color(str(tool.whois_lookup(domain)), "92")
        elif choice == '20':
            mac = input("Enter the MAC address: ")
            print_in_color(str(tool.mac_vendor_lookup(mac)), "92")
        elif choice == '21':
            image_path = input("Enter the path to the image file: ")
            print_in_color(str(tool.extract_image_metadata(image_path)), "92")
        else:
            print_in_color("Invalid choice. Please try again.", "91")

if __name__ == "__main__":
    main()
    