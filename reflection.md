1. Which issues were the easiest to fix, and which were the hardest? Why?
Ans-The easiest issues to fix were mostly formatting and naming errors reported by Flake8 and Pylint. Problems like missing blank lines, line length over 79 characters, or functions not following snake_case could be corrected quickly by adjusting spacing or renaming functions.
The hardest issues were the ones flagged by Bandit, such as the use of eval() and a bare except block. These required actual code changes and a deeper understanding of why they were unsafe. I had to rewrite parts of the logic to use safer alternatives and specific exception handling instead of suppressing errors.

2. Did the static analysis tools report any false positives? If so, describe one example.
Ans-Yes, there was one minor false positive related to file handling. Pylint flagged the use of the global statement even though it was necessary for updating shared data in the current context. The tool could not fully understand that this was intentional and safe in a small-scale script. Other than that, most of the reported issues were valid and improved the overall quality once resolved.


3. How would you integrate static analysis tools into your actual software development workflow? Consider continuous integration (CI) or local development practices.
Ans-I would integrate these tools into the development workflow using a combination of local checks and CI automation. During development, I would run Pylint, Flake8, and Bandit locally before each commit to catch basic syntax, style, and security issues early. In a team project, I would configure these tools to run automatically in a Continuous Integration (CI) pipeline — for example, using GitHub Actions — so that every push or pull request is analyzed, and builds fail if the code doesn’t meet quality standards.


4. What tangible improvements did you observe in the code quality, readability, or potential robustness after applying the fixes?
Ans-After applying the fixes, the code became much cleaner and easier to read. Functions now have clear names and proper documentation, spacing is consistent, and all file operations are handled safely. Removing the eval() call and adding specific exception handling made the program more secure and reliable. Overall, the structure now looks more professional and easier to maintain, while adhering closely to PEP8 and secure coding practice
