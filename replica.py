content = """

def escape(content):
	escaped_content = content.replace('\\\\', '\\\\\\\\').replace('\"', '\\\\\"')
	return f'content = \"\"\"{escaped_content}\"\"\"'

content = escape(content) + content

def main():
    print(content)

if __name__ == \"__main__\":
    main()
"""

def escape(content):
	escaped_content = content.replace('\\', '\\\\').replace('"', '\\"')
	return f'content = """{escaped_content}"""'

content = escape(content) + content

def main():
    print(content)

if __name__ == "__main__":
    main()

