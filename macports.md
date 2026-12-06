# Installing PLUMED with MacPorts

Install [MacPorts](https://www.macports.org/install.php) and run:

```bash
sudo port install plumed
plumed info --long-version
```

See the [PLUMED port page](https://ports.macports.org/port/plumed/) or run
`port variants plumed` to check the available build variants.

MacPorts also offers [plumed-devel](https://ports.macports.org/port/plumed-devel/)
as a development snapshot. The `plumed` and `plumed-devel` ports conflict.

The [gromacs-plumed port](https://ports.macports.org/port/gromacs-plumed/) loads
the MacPorts PLUMED kernel at runtime. Use the same MPI variant for both ports
if you enable MPI. To select a different compatible kernel, set `PLUMED_KERNEL`
to its full library path.
