import os


def field_count(line):
    # Brief scanner: a double-quote toggles the in-quotes flag wherever
    # it stands, except a doubled double-quote inside quotes, which is
    # one literal quote and leaves the flag on. Toggling twice also
    # leaves the flag on, so the flag over each stretch between
    # double-quotes is decided by the parity of the double-quotes
    # before it either way: stretches at an even index after splitting
    # on '"' sit outside quotes, and only their commas separate
    # fields. The count is one more than the outside-quote commas, so
    # an empty line has one field.
    if b'"' not in line:
        return line.count(b",") + 1
    parts = line.split(b'"')
    return 1 + sum(part.count(b",") for part in parts[::2])


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    name = sorted(names)[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    if data:
        lines = data.split(b"\n")
        if data.endswith(b"\n"):
            # The trailing LF ends the last line; no line follows it.
            # A file ending in two LFs keeps its empty last line.
            lines.pop()
    else:
        lines = []
    answer = "".join(f"{field_count(line)}\n" for line in lines)
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, name[:-3] + ".out")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(answer)


if __name__ == "__main__":
    main()
