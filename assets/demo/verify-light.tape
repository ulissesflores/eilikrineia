# Verify the public ledger from a fresh clone: standard library and ssh-keygen only, no private data, no keys.
# Recorded with charmbracelet/vhs from the repository root: vhs assets/demo/verify-light.tape
Output assets/demo/verify-light.gif
Set Shell "bash"
Set FontSize 16
Set Width 1200
Set Height 400
Set Padding 24
Set Theme "Builtin Light"
Set TypingSpeed 35ms
Env PS1 "$ "
Env PYTHONDONTWRITEBYTECODE "1"
Hide
Type "clear" Enter
Show
Type "# Verify the whole public ledger: every hash, every signature, the trust root" Enter
Sleep 600ms
Type "python3 eilikrineia.py verify" Enter
Sleep 26s
