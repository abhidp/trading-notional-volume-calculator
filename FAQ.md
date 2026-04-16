# Frequently Asked Questions (FAQ)

Here are the most common questions our users ask about the Notional Volume Calculator:

## 1. What does "Notional Volume" actually mean?
Notional volume represents the total, real market value of a leveraged position. When you buy 1 lot of EURUSD at a 1.0800 price, you are controlling €100,000. Your notional volume in USD is $108,000, even if your actual margin requirement was only a few hundred dollars. 

## 2. Is my trade data stored on your servers?
**Absolutely not.** As a privacy-first application, all data is processed strictly in your browser's memory and on our temporary application memory during the calculation. Your files are never written to disk, and all session data is permanently destroyed when you close the tab.

## 3. Why are some of my trades showing a "Skipped" message?
The calculator is designed explicitly for CFD instruments (Forex, Commodities, Indices, and Crypto). Currently, **Stock CFDs, ETFs, Options, and Futures** are unsupported and will be automatically skipped to prevent reporting inaccurate numbers. Support for Stock CFDs is planned for a future release.

## 4. Are the FX conversion rates live?
We use historical, end-of-day rates corresponding to the exact date your trade was closed. We use the Frankfurter API. This provides a much more mathematically accurate notional calculation than using today's current exchange rate for a trade from 3 months ago!

## 5. What platforms can I export my trades from?
Currently, our tool natively parses history reports from **MetaTrader 5 (MT5)** and **cTrader**. 

## 6. How do I get an output report for my records?
After your upload is processed, simply click the "Export / Download" buttons on the Results page. You can download the results as a raw `.csv` or save a nicely formatted `.html` offline report.

## 7. Do you support MetaTrader 4 (MT4)?
At this time, we only support MT5. MT4 exports in a different format (often HTML tables that vary substantially by broker). If there is strong community demand, we may add MT4 HTML table parsing in the future.
