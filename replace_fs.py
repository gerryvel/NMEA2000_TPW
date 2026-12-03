import os
import re
import shutil

Import("env")
print("Replace MKSPIFFSTOOL with mklittlefs.exe")
env.Replace (MKSPIFFSTOOL = "mklittlefs.exe")


def copy_firmware_bin(source, target, env):
    project_dir = env.subst("$PROJECT_DIR")
    build_dir = env.subst("$BUILD_DIR")
    firmware_bin = os.path.join(build_dir, env.subst("$PROGNAME") + ".bin")
    config_file = os.path.join(project_dir, "src", "configuration.h")
    with open(config_file, encoding="utf-8") as config:
        match = re.search(
            r'^\s*#define\s+VersionSoftware\s+"([^"]+)"',
            config.read(),
            re.MULTILINE,
        )
    if not match:
        raise ValueError(f"VersionSoftware not found in {config_file}")

    version = re.sub(r"[^A-Za-z0-9._-]+", "_", match.group(1)).strip("_")
    output_name = f"{env.subst('$PROGNAME')}_{version}.bin"
    output_dir = os.path.join(project_dir, "bin")
    os.makedirs(output_dir, exist_ok=True)
    shutil.copy2(firmware_bin, os.path.join(output_dir, output_name))


env.AddPostAction("$BUILD_DIR/${PROGNAME}.bin", copy_firmware_bin)
