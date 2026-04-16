# Troubleshooting Guide

If you are experiencing issues with the Trading Notional Volume Calculator, please refer to the solutions below before opening an issue on GitHub.

## "Invalid file type" or "No trades found in the file" Error

**Symptom:** You upload an Excel or CSV file, but the application rejects it.

**Solutions:**
1. **Wrong Export Process:** Ensure you exported the history correctly. For MT5, go to the History tab, right-click, select "Report", and save as "Open XML" (which generates an .xlsx file). Do not save as HTML.
2. **Missing Columns:** The parser expects certain columns (like Order, Time, Type, Volume, Symbol, Price). If your broker customizes the column names too much or removes them, the file might fail to parse.
3. **Empty History:** Ensure your selected date range in the trading platform actually contains closed trades. The app ignores pending orders and deposits/withdrawals.

## Many "fallback" Badges in FX Rates

**Symptom:** The result page successfully displays calculations, but the FX Source badges are predominantly yellow showing "fallback".

**Solutions:**
1. **API Rate Limiting:** The Frankfurter API handles historical FX rates. It is free but can occasionally experience downtime or rate limiting. 
2. **Weekend Dates:** If a trade closed on a weekend, the API may not return a rate for that exact day.
3. The fallback static rate is usually accurate enough for notional rough estimates, but we recommend trying again later if you need absolute precision.

## Values seem much higher than expected

**Symptom:** Your Notional Volume looks extremely high compared to your account balance.

**Solutions:**
1. **This is normal:** Remember, notional volume is the value of the positions *controlled*, not the margin used. A single 1-lot trade of EURUSD effectively transacts $100k+. If you make fifty 1-lot trades, your notional volume will be over $5 Million.
2. **Bad Contract Sizes:** If a specific instrument is completely skewed (e.g. BTCUSD showing trillions), contact support. The app has hardcoded contract defaults for commodities (Gold = 100oz, Silver = 5000oz). Some niche brokers change these default base contracts.

## Chatbot says "API Key not configured"

**Symptom:** You try to use the Support Agent bubble, but it replies with an error about the GEMINI_API_KEY.

**Solutions:**
1. You must get your own API Key from Google AI Studio. It is completely free.
2. If running locally, set the environment variable:
   ```bash
   # Windows
   $env:GEMINI_API_KEY="AIzaSy...your key..."
   
   # Mac/Linux
   export GEMINI_API_KEY="AIzaSy...your key..."
   ```
   Then restart your Flask server.
