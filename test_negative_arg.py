import sys
from field_calc.cli import main

# Mocking command line arguments
sys.argv = ['field-calc', 'add', '-1e-6', '0', '0', '0']
try:
    main()
    print("Success")
except SystemExit as e:
    print(f"Exited with {e}")
except Exception as e:
    print(f"Error: {e}")
