import os
import re
import sys
import urllib.request
from html import escape
from pathlib import Path

import yaml


def read_config_help():
    url = "https://raw.githubusercontent.com/plumed/plumed2/master/configure"
    try:
        with urllib.request.urlopen(url, timeout=30) as response:
            configure = response.read().decode("utf-8")
    except OSError as error:
        print(f"Could not download configure help: {error}", file=sys.stderr)
        return []

    features = configure.partition("Optional Features:")[2]
    features = features.partition("Some influential environment variables:")[0]
    options = []
    for line in features.splitlines():
        # Autoconf prints each flag at a fixed indentation and wraps its help.
        match = re.match(r"^  (--(?:enable|disable|with|without)-\S+)\s*(.*)$", line)
        if match:
            name, description = match.groups()
            options.append([name, description])
        elif options and line.startswith("    "):
            options[-1][1] += " " + line.strip()

    generic = {"--disable-option-checking", "--disable-FEATURE",
               "--enable-FEATURE[=ARG]", "--with-PACKAGE[=ARG]", "--without-PACKAGE"}
    return [(name, description.strip()) for name, description in options if name not in generic]


def create_configure(ofile, command, config_flags):
    arguments = []
    for argument in command.removeprefix("./configure").split():
        name = argument.split("=", 1)[0].replace("-", "")
        # A few compiler examples encode spaces within flag values as ampersands.
        text = escape(argument.replace("&", " "))
        if (Path("Modals") / f"{name}.md").is_file():
            text = f"""<button type="button" class="configure-option" onclick="openModal('{name}')">{text}</button>"""
        arguments.append(text)
    ofile.write('<pre class="fragment"><code>' + " ".join(["./configure", *arguments]) + '</code></pre>\n')
    if not config_flags:
        ofile.write("<p>Run <code>./configure --help</code> to see options and defaults for your source tree.</p>\n")
        return

    ofile.write('<details><summary>Configure options and defaults (development branch)</summary>\n<dl>\n')
    for name, description in config_flags:
        ofile.write(f"<dt><code>{escape(name)}</code></dt><dd>{escape(description)}</dd>\n")
    ofile.write("</dl></details>\n")


def build_computer_list(ofile, config_flags):
    computers = sorted(Path("computers").iterdir())
    for computer in computers:
        processfile(ofile, computer, config_flags)

    ofile.write('<p><label for="computer-topic">Cluster topic</label>\n')
    ofile.write('<select id="computer-topic" onchange="showComputer(this.value)">\n')
    ofile.write('<option value="">Select a topic</option>\n')
    for computer in computers:
        question = next(line.removeprefix("@question@").strip() for line in
                        computer.read_text().splitlines() if line.startswith("@question@"))
        ofile.write(f'<option value="{computer.name}">{escape(question)}</option>\n')
    ofile.write('</select></p>\n<div id="computediv"></div>\n')


def processfile(ofile, path, config_flags):
    ofile.write(f'<template id="{path.name}">\n')
    for line in path.read_text().splitlines():
        if line.startswith("@configure("):
            match = re.fullmatch(r'@configure\("(.*)"\s+[\w-]+\)@', line)
            if not match:
                raise ValueError(f"Invalid configure example in {path}: {line}")
            create_configure(ofile, match[1], config_flags)
        elif line == "@computer-data@":
            build_computer_list(ofile, config_flags)
        elif not line.startswith("@question@"):
            ofile.write(line + "\n")
    ofile.write("</template>\n")


def processInstallation():
    options = yaml.safe_load(Path("options.yml").read_text())
    page = Path("Installation.md")
    intro, endraw, tail = page.read_text().rpartition("{% endraw %}")
    if not endraw:
        raise ValueError("Missing endraw marker in Installation.md")
    config_flags = read_config_help()

    with page.open("w") as ofile:
        ofile.write(intro)
        ofile.write('\n<div markdown="0">\n')
        for section in sorted(Path("sections").iterdir()):
            processfile(ofile, section, config_flags)
        for modal in sorted(Path("Modals").glob("*.md")):
            ofile.write(f'<dialog id="{modal.stem}">\n')
            ofile.write(modal.read_text())
            ofile.write('\n<form method="dialog"><button>Close</button></form>\n</dialog>\n')

        ofile.write('<p><label for="install-method">How would you like to install PLUMED?</label>\n')
        ofile.write('<select id="install-method" onchange="showInstructions(this)">\n')
        for name, option in options.items():
            sections = " ".join(option["sections"])
            label = escape(option["question"])
            ofile.write(f'<option value="{name}" data-sections="{sections}">{label}</option>\n')
        ofile.write('</select></p>\n<div id="installdiv"></div>\n</div>\n')
        ofile.write(endraw + tail)


def addMDCodesToNavigation() :
   if not os.path.exists("md_notes.yml") :
      raise RuntimeError("No md_notes.yml file found")
   stream=open("md_notes.yml", "r")
   mdcodes=yaml.load(stream,Loader=yaml.BaseLoader)
   stream.close()

   f = open( "NAVIGATION.md", "r" )
   inp = f.read()
   f.close()

   ofile, efile, inmermaid = open( "NAVIGATION.md", "w+"), open( "EMBED.yml", "a"), False
   for line in inp.splitlines() :
        if "```mermaid" in line :
           inmermaid = True
           ofile.write( line + "\n")
        elif inmermaid and "flowchart TB" in line :
           ofile.write( line + "\n")
           n, inmermaid = 1, True
           for key, value in mdcodes.items() :
               if n==1 :
                  ofile.write("  A[MD codes] ~~~ C" + str(n) + "[Using with " +  key + "]\n")
               else :
                  if n<4 : ofile.write("  A ~~~ C" + str(n) + "[Using with " +  key + "]\n")
                  else : ofile.write("  C" + str(n-3) + " ~~~ C" + str(n) + "[Using with " +  key + "]\n")
               n = n + 1
        elif inmermaid and "```" in line :
           n, inmermaid = 1, False
           for key, value in mdcodes.items() :
               if value["patch"]=="yes" :
                  ofile.write("  click C" + str(n) + " \"" + key + ".md\" \"" + value["notes"] + "\";\n")
                  pfile = open( key + ".md", "w+" )
                  pfile.write("# Patching " + key + "\n")
                  pfile.write("To use PLUMED with " + key + " you need to use the `plumed patch` script to modify " + key + " before compiling.  This process is not difficult you can simply issue the command: \n")
                  pfile.write("```` \n")
                  pfile.write("plumed patch -p --runtime\n")
                  pfile.write("````\n")
                  pfile.write("Select the MD engine and version when prompted. Run `plumed patch --list-engines` to see which patches your PLUMED build provides.\n")
                  pfile.write("Once this script has completed you then proceed to compile " + key + " as you would normally do.\n")
                  pfile.write("## Patching options\n")
                  pfile.write("The way PLUMED is linked is controlled by a flag that is given to the `plumed patch` command. This flag can be set to any one of the following three options:\n");
                  pfile.write("* _--static_ With this flag PLUMED is linked as a collection of object files. This is only suggested if you absolutely need a static executable. Notice that when this setting is used it is often more difficult to configure the MD code properly as all the libraries that PLUMED depends on need to be specified properly. The `./configure` script does its best to look after all this for you but it cannot solve all the problems you might encounter. For example, we have had reports that this patching mode does not work properly on OSX.\n")
                  pfile.write("* _--shared_ This is the default mode for linking PLUMED. When this option is specified PLUMED is linked as a shared library.  One consequence of this is that when PLUMED is updated, there is no need to recompile the MD code.  Linking with the --shared option is superior to linking with --static as the libraries that PLUMED depends are linked automatically.  If, however, you later remove the directory where the version of PLUMED that you linked with then then MD code will not run anymore.\n")
                  pfile.write("* _--runtime_ If you patch your MD code using this option then you can choose the location of the PLUMED library at runtime by setting the environment variable PLUMED_KERNEL.  This option is probably the most flexible of the three, and we encourage system administrators to use this option when installing PLUMED on shared facilities. When this setting is used it is possible to update the PLUMED library and the MD code separately. Users can, thereore, combine the MD code with different versions of PLUMED at will. If you are using this option we would also recommend using a modulefile to set the runtime environment.\n")
                  pfile.write("Notice that the precise behaviour of the `--static` flag depends on the PLUMED version. For versions of PLUMED earlier than 2.5 there was no possibility to link PLUMED as a static library. In PLUMED 2.5 onwards, however, the `./configure` script tries to set up the system so that a `libplumed.a` file is produced. If an MD code is patched with PLUMED 2.5 or later and the `--static` option the MD code is linked against this static library.  If you wish to revert to the pre-version-2.5 behaviour and to just link with the object files you will need to configure PLUMED using the command:\n")
                  pfile.write("````\n")
                  pfile.write("./configure --disable-static-archive\n")
                  pfile.write("````\n")
                  pfile.close()
               else :
                  efile.write(key + ":\n")
                  efile.write("  location: " + value["site"] + "\n")
                  efile.write("  type: external\n")
                  ofile.write("  click C" + str(n) + " \"" + key + "\" \"" + value["notes"] + "\";\n")
               n = n + 1
           ofile.write( line + "\n" )
        else :
           ofile.write( line + "\n" )
   ofile.close()
   efile.close()

if __name__ == "__main__":
  # Process the navigation file to add all the stuff about the MD codes to the directory
  addMDCodesToNavigation()
  # Process the Installation file
  processInstallation()
