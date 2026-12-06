# Installation

Choose an installation method below. For a first installation, Conda works on
supported Linux and macOS systems, and MacPorts is available on macOS. To
compile PLUMED yourself, start with the local source build.

See the [installation overview](NAVIGATION.md) for links to MD-engine guides
and the [detailed source guide](installation_old.md) for more build options.

{% raw %}
<style>
  #install-method, #computer-topic {
    display: block;
    max-width: 100%;
  }
  #installdiv pre {
    white-space: pre-wrap;
  }
  .configure-option {
    font: inherit;
    padding: 0;
    border: 0;
    background: none;
    color: #155799;
    text-decoration: underline;
    cursor: pointer;
  }
  dialog {
    max-width: min(45rem, 90vw);
    max-height: 85vh;
    overflow: auto;
  }
  dialog::backdrop {
    background: rgba(0, 0, 0, 0.4);
  }
</style>
<script>
function copySection(name) {
  const section = document.getElementById(name);
  if (section instanceof HTMLTemplateElement) {
    return document.importNode(section.content, true);
  }
  const contents = document.createDocumentFragment();
  for (const child of section.childNodes) {
    contents.append(child.cloneNode(true));
  }
  return contents;
}

function showData(name, target) {
  document.getElementById(target).replaceChildren(copySection(name));
}

function showComputer(name) {
  if (name) {
    showData(name, "computediv");
  } else {
    document.getElementById("computediv").replaceChildren();
  }
}

function showInstructions(select) {
  const sections = select.selectedOptions[0].dataset.sections.split(" ");
  document.getElementById("installdiv").replaceChildren(...sections.map(copySection));
}

function openModal(name) {
  const dialog = document.getElementById(name);
  if (!dialog.open) {
    dialog.showModal();
  }
}

document.addEventListener("DOMContentLoaded", () => {
  showInstructions(document.getElementById("install-method"));
});
</script>

<noscript><p>Enable JavaScript to switch installation methods, or open the
<a href="installation_old.html">detailed source guide</a>.</p></noscript>
{% endraw %}
