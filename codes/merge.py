import pandas as pd
codes = pd.read_csv("bandcamp_codes.csv")
contacts = pd.read_csv("mailing_list.csv")

codes.columns = codes.columns.str.strip()
contacts.columns = contacts.columns.str.strip()

if len(contacts) > len(codes):
    raise ValueError(f"Too many contacts")
result = pd.concat(
        [
            codes.reset_index(drop=True),
            contacts[["Name", "Email"]].reset_index(drop=True)
        ],
        axis=1
        )

result["used"] = False
result.to_csv("codes_with_contacts.csv", index=False)
