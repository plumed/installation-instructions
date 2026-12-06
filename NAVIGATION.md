#  PLUMED Installation: An interactive guide

There are a variety of different ways of getting your hands on PLUMED.  For example you can:

* Install it from [Conda](conda.md).  See [here](https://docs.conda.io/en/latest/miniconda.html) for more info on Conda.
* Install it from [MacPorts](macports.md).  See [here](https://www.macports.org) for more information on macports.
* Compile it yourself

If you just want to run the code on your local machine to do the exercises for the tutorials here we would recommend installing 
PLUMED from Conda. However, if you want to use PLUMED to do production calculations we would recommend compiling 
it yourself. 

Download a [PLUMED source release](https://github.com/plumed/plumed2/releases),
unpack it and enter the extracted directory. For a personal installation on
Linux or macOS, run:

```bash
./configure --prefix="$HOME/opt"
make -j 4
make install
export PATH="$HOME/opt/bin:$PATH"
plumed info --long-version
```

The example builds the default module selection. If your lesson requires an
optional module, check the release’s configure options and dependencies before
building. Use `--enable-modules=all` to consider optional modules.

Choose the final destination with `--prefix` when you configure. In PLUMED 2.11
and later, `make` prepares the native installation, including any selected
extensions. For a system prefix, run `make` as your normal user before
`sudo make install`. The last step copies the prepared files using system
utilities. Run `make` again after source or build-option changes to refresh
the files. Run `make doc` before installing to include generated manuals.

For packaging, keep the same final prefix and use
`make install DESTDIR=/absolute/staging/path` to collect the installation under
a temporary root. Building separate extensions requires Python 3.8 or later.
See the [extension build guide](https://github.com/plumed/plumed2/blob/master/extensions/README.md)
if you need to build modules against an installed kernel.

For more details, see the [source installation guide](installation_old.md) or
the [interactive installation guide](Installation.md).

You will most likely want to use PLUMED in tandem with an MD code. For some MD codes we regularly test the interfaces between them and 
PLUMED.  We display the results obtained from these tests and the installation scripts that we use for thse tests 
[here](http://plumed-testcenter.github.io).  If you are using an MD code that doesn't appear on that website you can find the information
we have on using it in tandem with PLUMED from the following chart. 

```mermaid
flowchart TB;
```

No actions were used in this tutorial so if you click on the link below (which is generated automatically) you will be taken to an empty 
version of the action list page of the PLUMED manual.
