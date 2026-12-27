from pathlib import Path
import shutil

penguin_picture = Path(__file__).with_name("penguin.jpg")
penguin_output = Path("/output/entry.png")
penguin_output.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(str(penguin_picture), str(penguin_output))
