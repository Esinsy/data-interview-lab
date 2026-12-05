# pd.set_option("display.max_rows", None) ---> Unmasked all masked rows
# pd.get_option("display.max_rows") -----> Shows Current Rows

# pd.set_option("display.max_rows", 100) ----> Shows 100 Rows and Values

""" 

describe() for Text Columns
By default, describe() only summarizes numeric columns. To include text columns, use df.describe(include='all'). This adds count, unique, top (most frequent value), and frequency.

"""
# Comment on the why, not the what. Use # for single-line comments.

# Renaming Columns

"""
cols = techcorp_workforce[["first_name", "joining_date"]]
cols.rename(columns={
    "first_name": "First Name",
    "joining_date": "Hire Date"
})
"""

"""String Concatenation Only Works on Strings
If one of the columns is numeric, the + operator will try to do math instead of concatenation. Convert to string first with .astype(str): df["id"].astype(str) + " - " + df["name"]."""