# AutoDialer - Automated Phone Calling System

Simple autodialer using Twilio API to make automated calls to a list of phone numbers.

## Features

- 📞 Automated calling to multiple numbers
- 🎙️ Custom voice messages
- ⏱️ Configurable delays between calls
- 📝 Call logging
- ✅ Error handling
- 🔒 Secure credential management

## Prerequisites

1. **Twilio Account** (Free trial available)
   - Sign up at: https://www.twilio.com/try-twilio
   - Get $15 free credit for testing

2. **Twilio Phone Number**
   - Purchase or get a free trial number
   - Must be verified for outbound calls

3. **Python 3.7+**

## Quick Setup (3 Steps)

### Step 1: Install Dependencies
```bash
cd autodialer
pip install -r requirements.txt
```

### Step 2: Configure Twilio Credentials

Create `.env` file:
```bash
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_PHONE_NUMBER=+1234567890
```

Get credentials from: https://console.twilio.com/

### Step 3: Add Phone Numbers

Edit `phone_numbers.txt`:
```
+1234567890
+1987654321
+1555123456
```

**Important:** Include country code (e.g., +1 for US)

## Usage

### Basic Usage
```bash
python autodialer.py
```

The script will:
1. Load phone numbers from `phone_numbers.txt`
2. Ask for a message to speak
3. Confirm before dialing
4. Make calls with 5-second delays
5. Save log to `call_log.txt`

### Example Session
```
AUTODIALER - Twilio Automated Calling
✓ AutoDialer initialized
✓ From number: +1234567890
✓ Loaded 5 phone numbers

CALL MESSAGE
Enter message to speak (or press Enter for default):
> Hello, this is a reminder about your appointment tomorrow.

READY TO DIAL
Numbers to call: 5
Message: Hello, this is a reminder about your appointment tomorrow.

Proceed with calls? (yes/no): yes

[1/5]
⏳ Calling: +1234567890
✓ Call initiated: CAxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
  Status: queued
⏳ Waiting 5s before next call...

[2/5]
⏳ Calling: +1987654321
✓ Call initiated: CAxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
  Status: queued
...

DIALING COMPLETE
✓ Successful: 5
✗ Failed: 0
Total: 5

✓ Call log saved to: call_log.txt
```

## Configuration

### Delay Between Calls
Edit `autodialer.py`:
```python
dialer.dial_all(numbers, delay=10, message=message)  # 10 seconds
```

### Custom Message
You can:
1. Enter message when prompted
2. Or edit default in code:
```python
message = "Your custom default message here"
```

### Custom TwiML URL
For advanced call flows, add to `.env`:
```bash
TWIML_URL=https://your-server.com/twiml
```

## Phone Number Format

**Correct formats:**
```
+1234567890          # US number
+441234567890        # UK number
+919876543210        # India number
```

**Incorrect formats:**
```
1234567890           # Missing +
(123) 456-7890       # Has formatting
123-456-7890         # Has dashes
```

## Call Log

After dialing, check `call_log.txt`:
```
AUTODIALER CALL LOG
============================================================

To: +1234567890
SID: CAxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
Status: queued
Time: 2024-01-01 10:30:00
------------------------------------------------------------
To: +1987654321
SID: CAxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
Status: queued
Time: 2024-01-01 10:30:05
------------------------------------------------------------
```

## Twilio Setup Guide

### 1. Create Twilio Account
1. Go to https://www.twilio.com/try-twilio
2. Sign up (free trial gives $15 credit)
3. Verify your email and phone

### 2. Get Credentials
1. Go to https://console.twilio.com/
2. Find your **Account SID** and **Auth Token**
3. Copy to `.env` file

### 3. Get Phone Number
1. Go to Phone Numbers → Buy a Number
2. Choose a number (free with trial)
3. Copy number to `.env` file

### 4. Verify Numbers (Trial Account)
For trial accounts, you must verify recipient numbers:
1. Go to Phone Numbers → Verified Caller IDs
2. Add and verify each number you want to call
3. Enter verification code sent via SMS

## Cost Estimation

### Twilio Pricing (US)
- **Outbound calls**: $0.013 per minute
- **Phone number**: $1/month
- **Free trial**: $15 credit

### Example Costs
- 10 calls × 1 minute = $0.13
- 100 calls × 1 minute = $1.30
- Very affordable for small-scale use!

## Limitations

### Trial Account Limitations
- Can only call verified numbers
- Calls include trial message
- Limited to verified caller IDs

### Production Account
- No restrictions
- No trial message
- Can call any number

## Troubleshooting

### Error: "Missing Twilio credentials"
**Solution:** Create `.env` file with credentials
```bash
TWILIO_ACCOUNT_SID=ACxxxxx...
TWILIO_AUTH_TOKEN=xxxxx...
TWILIO_PHONE_NUMBER=+1234567890
```

### Error: "Unable to create record"
**Solution:** 
- Verify phone number format includes country code
- For trial accounts, verify recipient numbers first
- Check Twilio account has credits

### Error: "The number is unverified"
**Solution:** 
- Go to Twilio Console → Verified Caller IDs
- Add and verify the number
- Or upgrade to paid account

### Calls not connecting
**Solution:**
- Check phone number format
- Verify Twilio number is active
- Check account balance
- Review call logs in Twilio Console

## Advanced Features

### Custom Call Script (TwiML)

Create a TwiML file on your server:
```xml
<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Say voice="alice">Hello! This is an automated reminder.</Say>
    <Pause length="1"/>
    <Say>Your appointment is tomorrow at 3 PM.</Say>
    <Gather numDigits="1" action="/handle-response">
        <Say>Press 1 to confirm, or 2 to reschedule.</Say>
    </Gather>
</Response>
```

Add URL to `.env`:
```bash
TWIML_URL=https://your-server.com/twiml.xml
```

### Programmatic Usage

```python
from autodialer import AutoDialer

# Create dialer
dialer = AutoDialer()

# Load numbers
numbers = dialer.load_numbers('phone_numbers.txt')

# Make calls
dialer.dial_all(
    numbers=numbers,
    delay=10,  # 10 seconds between calls
    message="Your custom message here"
)
```

## Best Practices

1. **Test First**
   - Test with your own number first
   - Verify message sounds correct
   - Check timing and delays

2. **Respect Recipients**
   - Don't call too frequently
   - Respect do-not-call lists
   - Provide opt-out option

3. **Monitor Costs**
   - Check Twilio usage dashboard
   - Set up billing alerts
   - Monitor call success rates

4. **Legal Compliance**
   - Follow TCPA regulations (US)
   - Comply with local laws
   - Get consent before calling

5. **Error Handling**
   - Review call logs
   - Handle failed calls
   - Retry logic for important calls

## Security

- ✅ Never commit `.env` file
- ✅ Keep credentials secure
- ✅ Use environment variables
- ✅ Rotate tokens regularly
- ✅ Monitor for unusual activity

## File Structure

```
autodialer/
├── autodialer.py          # Main script
├── requirements.txt       # Dependencies
├── .env                   # Your credentials (create this)
├── .env.example          # Template
├── phone_numbers.txt     # Numbers to call
├── call_log.txt          # Generated log
└── README.md             # This file
```

## Example Use Cases

1. **Appointment Reminders**
   - Medical appointments
   - Service reminders
   - Event notifications

2. **Emergency Alerts**
   - Weather warnings
   - System outages
   - Security alerts

3. **Marketing Campaigns**
   - Product announcements
   - Special offers
   - Survey invitations

4. **Customer Service**
   - Order confirmations
   - Delivery updates
   - Follow-up calls

## Legal Disclaimer

**Important:** Automated calling is regulated by law in many countries.

- **US:** Follow TCPA (Telephone Consumer Protection Act)
- **EU:** Follow GDPR and ePrivacy Directive
- **Other:** Check local regulations

**Requirements:**
- Get consent before calling
- Provide opt-out mechanism
- Respect do-not-call lists
- Identify yourself clearly
- Call during appropriate hours

**This tool is for educational and legitimate business purposes only.**

## Support

### Twilio Support
- Documentation: https://www.twilio.com/docs
- Support: https://support.twilio.com/
- Community: https://www.twilio.com/community

### Common Issues
- Check Twilio Console for detailed error logs
- Verify account status and credits
- Review phone number verification
- Test with Twilio's test credentials first

## Alternatives

If Twilio doesn't work for you:

1. **Plivo** - Similar to Twilio
2. **Vonage (Nexmo)** - Voice API
3. **Bandwidth** - Communication API
4. **Telnyx** - Carrier-grade voice

## License

MIT License - Use freely for your projects!

## Credits

Built with:
- Twilio Voice API
- Python
- python-dotenv

---

**Quick Start:**
1. Get Twilio account
2. Add credentials to `.env`
3. Add numbers to `phone_numbers.txt`
4. Run `python autodialer.py`

**Cost:** ~$0.013 per minute + $1/month for number

**Perfect for:** Reminders, alerts, notifications, small campaigns

---

Made with ❤️ for automated calling needs
