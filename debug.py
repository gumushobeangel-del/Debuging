def clean_database(record_ids):
# Requirement: Remove all odd numbers from the list

   for record_id in record_ids[:]:
    if record_id % 2 != 0:
     record_ids.remove(record_id)
   return record_ids
# Test Case
data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database(data)
print(f"Final List: {cleaned}")
# EXPECTED: [4, 6, 10]
# ACTUAL: [3, 4, 6, 9, 10]

# HOW I DEBUGGED MY CODE:
# 1. I ran the code and noticed the output still contained odd numbers, which was unexpected.
# 2. I first verified the filtering condition and confirmed it was correct for identifying odd numbers.
# 3. I then inspected how the list was being updated and found that .remove() was used inside a loop
#    that iterates over the same list, which can lead to skipped elements or inconsistent results.
# 4. I also discovered that the return statement was incorrectly placed inside the loop, causing the
#    function to stop after the first iteration.
# 5. I fixed the issue by ensuring the loop completes fully and restructuring the logic to avoid
#    modifying the list during iteration.
# 6. Final solution uses a safer approach that filters the list correctly and returns the expected result.

