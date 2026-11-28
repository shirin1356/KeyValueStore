
import subprocess
import tempfile
from pathlib import Path

#find the database program
program = Path(__file__).with_name("database.py").resolve()

#use a temporary folder to avoid changing the original data.db
with tempfile.TemporaryDirectory() as folder:

    #test SET, GET, DEL and EXISTS
    result = subprocess.run(
        ["python", str(program)],
        input="SET name Sara\nGET name\nEXISTS name\nDEL name\nGET name\nEXIT\n",
        text=True,
        capture_output=True,
        cwd=folder,
        check=True
    )

    #check if the output matches the expected result
    assert result.stdout.splitlines() == ["OK", "Sara", "1", "1", "NULL"]

    print("Basic tests passed!")



    #save a key and value
    subprocess.run(
        ["python", str(program)],
        input="SET city Plano\nEXIT\n",
        text=True,
        capture_output=True,
        cwd=folder,
        check=True
    )

    #restart the program and retrieve the saved value
    result = subprocess.run(
        ["python", str(program)],
        input="GET city\nEXIT\n",
        text=True,
        capture_output=True,
        cwd=folder,
        check=True
    )

    #check if the saved value was recovered
    assert result.stdout.splitlines() == ["Plano"]

    print("Persistence test passed!")


