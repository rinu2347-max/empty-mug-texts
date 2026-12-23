import pathlib, subprocess, sys
def test_entry():
    lines=[l for l in pathlib.Path("entry.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
    assert len(lines)==1 and len(lines[0])<=160 and "mug" in lines[0].lower()
def test_main_exit0():
    r=subprocess.run([sys.executable,"main.py"],capture_output=True,text=True)
    assert r.returncode==0 and "mug" in r.stdout.lower()
if __name__=="__main__":
    test_entry(); test_main_exit0(); print("all tests passed")
