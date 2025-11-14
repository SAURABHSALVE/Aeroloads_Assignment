"""
Simple Autodialer using Twilio API
Makes automated calls to a list of phone numbers
"""

import os
import time
from datetime import datetime
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

class AutoDialer:
    def __init__(self):
        # Load credentials from .env
        self.account_sid = os.getenv('TWILIO_ACCOUNT_SID')
        self.auth_token = os.getenv('TWILIO_AUTH_TOKEN')
        self.from_number = os.getenv('TWILIO_PHONE_NUMBER')
        self.twiml_url = os.getenv('TWIML_URL', '')
        
        # Validate credentials
        if not all([self.account_sid, self.auth_token, self.from_number]):
            raise ValueError("Missing Twilio credentials in .env file")
        
        # Initialize Twilio client
        self.client = Client(self.account_sid, self.auth_token)
        self.call_log = []
        
        print("✓ AutoDialer initialized")
        print(f"✓ From number: {self.from_number}")
    
    def load_numbers(self, filename='phone_numbers.txt'):
        """Load phone numbers from file"""
        numbers = []
        
        try:
            with open(filename, 'r') as f:
                for line in f:
                    line = line.strip()
                    # Skip empty lines and comments
                    if line and not line.startswith('#'):
                        # Clean phone number
                        number = ''.join(c for c in line if c.isdigit() or c == '+')
                        if number:
                            numbers.append(number)
            
            print(f"✓ Loaded {len(numbers)} phone numbers")
            return numbers
        
        except FileNotFoundError:
            print(f"✗ File not found: {filename}")
            return []
        except Exception as e:
            print(f"✗ Error loading numbers: {e}")
            return []
    
    def make_call(self, to_number, message=""):
        """Make a single call"""
        try:
            print(f"\n⏳ Calling: {to_number}")
            
            # Create TwiML for the call
            if self.twiml_url:
                # Use custom TwiML URL
                call = self.client.calls.create(
                    to=to_number,
                    from_=self.from_number,
                    url=self.twiml_url
                )
            else:
                # Use default message
                default_message = message or "Hello, this is an automated call. Thank you."
                twiml = f'<Response><Say>{default_message}</Say></Response>'
                
                call = self.client.calls.create(
                    to=to_number,
                    from_=self.from_number,
                    twiml=twiml
                )
            
            # Log the call
            call_info = {
                'to': to_number,
                'sid': call.sid,
                'status': call.status,
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
            self.call_log.append(call_info)
            
            print(f"✓ Call initiated: {call.sid}")
            print(f"  Status: {call.status}")
            
            return True
            
        except Exception as e:
            print(f"✗ Call failed: {e}")
            
            # Log failed call
            call_info = {
                'to': to_number,
                'sid': 'FAILED',
                'status': f'Error: {str(e)}',
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            self.call_log.append(call_info)
            
            return False
    
    def dial_all(self, numbers, delay=5, message=""):
        """Dial all numbers with delay between calls"""
        
        if not numbers:
            print("No numbers to dial!")
            return
        
        print(f"\n{'='*60}")
        print(f"STARTING AUTODIALER")
        print(f"{'='*60}")
        print(f"Total numbers: {len(numbers)}")
        print(f"Delay between calls: {delay} seconds")
        print(f"{'='*60}")
        
        successful = 0
        failed = 0
        
        for i, number in enumerate(numbers, 1):
            print(f"\n[{i}/{len(numbers)}]")
            
            # Make the call
            if self.make_call(number, message):
                successful += 1
            else:
                failed += 1
            
            # Delay before next call (except for last one)
            if i < len(numbers):
                print(f"⏳ Waiting {delay}s before next call...")
                time.sleep(delay)
        
        # Print summary
        print(f"\n{'='*60}")
        print(f"DIALING COMPLETE")
        print(f"{'='*60}")
        print(f"✓ Successful: {successful}")
        print(f"✗ Failed: {failed}")
        print(f"Total: {len(numbers)}")
        print(f"{'='*60}")
        
        # Save log
        self.save_log()
    
    def save_log(self, filename='call_log.txt'):
        """Save call log to file"""
        try:
            with open(filename, 'w') as f:
                f.write("AUTODIALER CALL LOG\n")
                f.write("="*60 + "\n\n")
                
                for call in self.call_log:
                    f.write(f"To: {call['to']}\n")
                    f.write(f"SID: {call['sid']}\n")
                    f.write(f"Status: {call['status']}\n")
                    f.write(f"Time: {call['timestamp']}\n")
                    f.write("-"*60 + "\n")
            
            print(f"\n✓ Call log saved to: {filename}")
            
        except Exception as e:
            print(f"✗ Error saving log: {e}")

def main():
    print("\n" + "="*60)
    print("AUTODIALER - Twilio Automated Calling")
    print("="*60)
    
    try:
        # Create autodialer
        dialer = AutoDialer()
        
        # Load phone numbers
        numbers = dialer.load_numbers('phone_numbers.txt')
        
        if not numbers:
            print("\n✗ No phone numbers found!")
            print("Add numbers to phone_numbers.txt (one per line)")
            return
        
        # Get message (optional)
        print("\n" + "="*60)
        print("CALL MESSAGE")
        print("="*60)
        print("Enter message to speak (or press Enter for default):")
        message = input("> ").strip()
        
        if not message:
            message = "Hello, this is an automated call. Thank you for your time."
        
        print(f"\nMessage: {message}")
        
        # Confirm before dialing
        print("\n" + "="*60)
        print("READY TO DIAL")
        print("="*60)
        print(f"Numbers to call: {len(numbers)}")
        print(f"Message: {message}")
        
        confirm = input("\nProceed with calls? (yes/no): ").strip().lower()
        
        if confirm != 'yes':
            print("Cancelled.")
            return
        
        # Start dialing
        dialer.dial_all(numbers, delay=5, message=message)
        
    except ValueError as e:
        print(f"\n✗ Configuration Error: {e}")
        print("\nMake sure .env file has:")
        print("  TWILIO_ACCOUNT_SID=your_account_sid")
        print("  TWILIO_AUTH_TOKEN=your_auth_token")
        print("  TWILIO_PHONE_NUMBER=+1234567890")
    except KeyboardInterrupt:
        print("\n\n⚠ Cancelled by user")
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
