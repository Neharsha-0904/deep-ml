-- Duplicated (email, signup_date) keys
SELECT email,signup_date,count(*) copies,copies-1 extra_rows
from signups group by email,signup_date
having copies >1


