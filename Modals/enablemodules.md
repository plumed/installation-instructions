<div class="modal-header">
<h2>--enable-modules option</h2>
</div>
<div class="modal-body">
<p>PLUMED is made up of modules. Some of these are used more frequently than others and so the ones that we believe that are used
less often are disabled in a default compilation. If you configure using the option <code>--enable-modules=all</code> the build considers these
modules and reports missing dependencies. This option would be recommended if you are compiling the code for multiple users and if you are not sure of those
users need.</p>

<p>Use <code>./configure --help</code> in your source tree for the module selection syntax. For example, PLUMED 2.11 can add VES to the default selection with <code>--enable-modules=+ves</code>.</p>
</div>
