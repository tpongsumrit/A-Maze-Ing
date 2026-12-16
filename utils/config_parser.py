"""อ่านและตรวจสอบไฟล์ config ของเขาวงกต"""

from typing import TypedDict


class MazeParams(TypedDict):
    """ค่าตั้งค่าของเขาวงกตที่ผ่านการตรวจสอบแล้ว"""

    width: int
    height: int
    entry: tuple[int, int]
    exit: tuple[int, int]
    output_file: str
    perfect: bool
    seed: int | None
    algorithm: str


def parse_lines(content: str) -> dict[str, str] | None:
    """แปลงบรรทัด KEY=VALUE เป็น dictionary

    คืนค่า None และแสดง error ถ้ารูปแบบไม่ถูกต้อง
    """
    data: dict[str, str] = {}
    for lineno, raw_line in enumerate(content.splitlines(), 1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            print(f"Error line {lineno}: expected KEY=VALUE")
            return None
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip()
        if not key:
            print(f"Error line {lineno}: empty key")
            return None
        if key in data:
            print(f"Error line {lineno}: duplicate key '{key}'")
            return None
        data[key] = value
    return data


def build_config(data: dict[str, str]) -> MazeParams | None:
    """ตรวจสอบค่า config และคืนค่าพารามิเตอร์ที่มี type ถูกต้อง"""
    mandatory_keys = (
        "WIDTH",
        "HEIGHT",
        "ENTRY",
        "EXIT",
        "OUTPUT_FILE",
        "PERFECT",
    )
    for key in mandatory_keys:
        if key not in data:
            print(f"Error: missing mandatory key '{key}'")
            return None

    try:
        width = int(data["WIDTH"])
        height = int(data["HEIGHT"])
    except ValueError:
        print("Error: WIDTH and HEIGHT must be integers")
        return None
    if width <= 0 or height <= 0:
        print("Error: WIDTH and HEIGHT must be positive")
        return None

    try:
        entry_parts = data["ENTRY"].split(",")
        exit_parts = data["EXIT"].split(",")
        if len(entry_parts) != 2 or len(exit_parts) != 2:
            raise ValueError("ENTRY and EXIT must be 'x,y'")
        entry = (int(entry_parts[0]), int(entry_parts[1]))
        exit_coord = (int(exit_parts[0]), int(exit_parts[1]))
    except ValueError as exc:
        print(f"Error: {exc}")
        return None

    if not (0 <= entry[0] < width and 0 <= entry[1] < height):
        print(f"Error: ENTRY {entry} is outside the maze")
        return None
    if not (0 <= exit_coord[0] < width and 0 <= exit_coord[1] < height):
        print(f"Error: EXIT {exit_coord} is outside the maze")
        return None
    if entry == exit_coord:
        print("Error: ENTRY and EXIT must be different")
        return None

    output_file = data["OUTPUT_FILE"].strip()
    if not output_file:
        print("Error: OUTPUT_FILE must not be empty")
        return None

    raw_perfect = data["PERFECT"].strip().lower()
    if raw_perfect == "true":
        perfect = True
    elif raw_perfect == "false":
        perfect = False
    else:
        print(f"Error: PERFECT must be True or False, got '{raw_perfect}'")
        return None

    seed: int | None = None
    if "SEED" in data:
        try:
            seed = int(data["SEED"])
        except ValueError:
            print(f"Error: SEED must be an integer, got '{data['SEED']}'")
            return None
        
    algorithm = data.get("ALGORITHM", "kruskal").strip().lower()
    if not algorithm:
        algorithm = "huntandkill"

    print(f"{algorithm}")

    return {
        "width": width,
        "height": height,
        "entry": entry,
        "exit": exit_coord,
        "output_file": output_file,
        "perfect": perfect,
        "seed": seed,
        "algorithm": algorithm,
    }
