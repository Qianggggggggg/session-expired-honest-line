"""Entry for the make.fun bounty: Your Session Has Expired: The One-Line Version That Hurts"""
import os

LINE = "Your session has expired. For your security, we saved nothing: not the form, not the cart, not the 40 minutes you spent proving you're not a robot. Please log in again and start over, securely."

assert 1 <= len(LINE) <= 199

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
