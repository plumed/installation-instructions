<div class="modal-header">
<h2>--prefix option</h2>
</div>
<div class="modal-body">
<p><code>--prefix</code> sets the final installation directory when you run
<code>./configure</code>. The default is <code>/usr/local</code>. Use a directory
you can write to for a personal installation:</p>
<pre class="fragment">./configure --prefix="$HOME/opt"</pre>
<p>The default locations under that prefix are <code>bin</code> for executables,
<code>lib</code> for libraries, <code>include</code> for headers, and
<code>share/doc/plumed</code> for manuals. Run <code>./configure --help</code>
for directory overrides such as <code>--bindir</code> and <code>--libdir</code>.</p>
</div>
