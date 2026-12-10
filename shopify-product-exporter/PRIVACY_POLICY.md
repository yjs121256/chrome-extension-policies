# Privacy Policy – Shopify Product Exporter – Full Catalog CSV

_Last updated: December 11, 2026_

This privacy policy explains how the Chrome extension **Shopify Product Exporter – Full Catalog CSV** ("the extension"), published by **윤주컴퍼니 (Jiseong Yun)**, handles data.

**Summary: The extension does not collect, sell, or share your personal data. Product data is read and converted to CSV entirely inside your browser. The only network request the extension makes on its own is a license-key check with Polar, our payment and license provider, and only if you have activated a paid license.**

## 1. What the extension does

The extension reads the public product feed (`/products.json`) of the Shopify store in the tab you are viewing, and saves the products, variants, SKUs, prices and image URLs as a CSV file on your computer.

## 2. Data processed in your browser

- **Store product data.** When you click **Export**, the extension reads the store's public `/products.json` feed from the active tab. This data is processed in your browser to build the CSV file. It is not sent to us or to any third party.
- **Exported files.** The CSV is saved to your computer through your browser's normal download. We never receive a copy.
- **License key.** If you buy the Pro license, you enter the license key from your purchase email. The key, its status, and the time it was last checked are stored locally in your browser (`chrome.storage.local`) so you don't have to re-enter it.

## 3. Data sent to third parties

- **Polar (license validation).** To confirm that a Pro license is valid, the extension sends the license key you entered and our Polar organization ID to Polar's license API (`https://api.polar.sh`). This happens when you activate a key and about once every 24 hours afterwards while the key is saved. Like any web request, this also reveals your IP address to Polar. Polar handles this data under its own privacy policy: https://polar.sh/legal/privacy-policy
- **Polar checkout.** If you click the purchase link, your browser opens Polar's checkout page (`buy.polar.sh`). Any information you enter there (for example your email address and payment details) is collected by Polar, not by the extension.

## 4. What we do not do

- We do not collect names, email addresses, passwords, cookies, browsing history, or form data.
- We do not use analytics, advertising, tracking pixels, or remote code.
- We do not sell or transfer user data to third parties, and we do not use it for creditworthiness, lending, or advertising.
- We do not use or transfer user data for purposes unrelated to the extension's single purpose (exporting a Shopify store's product catalog to CSV) or to determine creditworthiness or for lending purposes.

## 5. Permissions

- `activeTab`: temporary access to the tab you click the extension on, to detect the Shopify store and read its product feed.
- `scripting`: runs the bundled function in that tab that reads the public product feed.
- `storage`: saves your license key and its status locally in your browser.
- Host permission `https://api.polar.sh/*`: allows the license-key check described in section 3.

## 6. Data retention and removal

Your license key stays in your browser's local extension storage until you click **remove key** in the popup or uninstall the extension. Exported CSV files stay on your computer until you delete them. Purchase records held by Polar are governed by Polar's privacy policy.

## 7. Changes to this policy

If the extension's data handling changes, we will update this policy and its "Last updated" date before releasing the change.

## 8. Contact

Questions about this policy or the extension: **yjs121256@gmail.com**

Publisher: 윤주컴퍼니 (Jiseong Yun)
