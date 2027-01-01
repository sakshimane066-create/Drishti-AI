from modules.language_manager import describe, parse_command

assert parse_command("What is on my left?") == "left"
assert parse_command("माझ्या समोर काय आहे") == "centre"
assert parse_command("Change language to Marathi") == "mr"
assert parse_command("banana") is None
assert "कुर्सी" in describe([{"name": "chair", "position": "in the centre"}], "hi")
print("All language tests passed")
