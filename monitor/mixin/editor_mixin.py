from pathlib import Path

from globals import settings_config


class EditorMixin:
    def get_editor_type(self, file_path: str) -> str:
        """Determine editor type based on file extension"""
        ext = Path(file_path).suffix.lower()
        mappings = settings_config.get("editor.mappings")
        return mappings.get(ext, settings_config.get("editor.default"))

    def get_language_mode(self, file_path: str) -> str:
        """Determine language mode for display"""
        ext = Path(file_path).suffix.lower()

        language_modes = settings_config.get("editor.language_modes")

        if ext in language_modes:
            return language_modes[ext]

        # Fallback to editor type if binary
        editor_type = self.get_editor_type(file_path)
        if editor_type == "binary":
            return "Binary"

        return "Plain Text"

    def read_binary_file_content(self, path: Path) -> str:
        """Read binary file content"""
        # Read as bytes and convert to hex dump
        data = path.read_bytes()
        # Limit size for performance
        if len(data) > 1024 * 64:  # 64KB limit for display
            data = data[: 1024 * 64]
            content = "<Binary file too large, showing first 64KB>\n"
        else:
            content = ""

        # Create hex dump
        # Format: 00000000  00 01 02 03 04 05 06 07  08 09 0a 0b 0c 0d 0e 0f  |................|

        # hex_str = binascii.hexlify(data).decode("ascii")

        # Format nicely
        formatted_lines = []
        for i in range(0, len(data), 16):
            chunk = data[i : i + 16]
            hex_chunk = " ".join(f"{b:02x}" for b in chunk)

            # Add extra space after 8 bytes
            if len(chunk) > 8:
                hex_chunk = hex_chunk[:24] + " " + hex_chunk[24:]

            ascii_chunk = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)

            line = f"{i:08x}  {hex_chunk:<48}  |{ascii_chunk}|"
            formatted_lines.append(line)

        content += "\n".join(formatted_lines)

        return content

    def read_file_content(self, editor_type: str, path: Path) -> str:
        # Read content based on type
        try:
            if editor_type == "binary":
                # Read as bytes and convert to hex dump
                return self.read_binary_file_content(path)
            else:
                # Text or Markdown
                return path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            if editor_type != "binary":
                # Fallback if text read fails but wasn't detected as binary
                return "<Unicode Decode Error: File might be binary but configured as text>"
            else:
                return "<Error reading binary file>"
        except Exception as e:
            return f"<读取文件出错: {e}>"
