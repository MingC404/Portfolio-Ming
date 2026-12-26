export function createProjectActions(project, { onCasePage = false } = {}) {
  const group = document.createElement('div');
  group.className = onCasePage ? 'project-buttons-group' : 'project-quick-links';
  const actions = onCasePage
    ? project.actions
    : [{ label: 'View', href: project.mainLink }, ...project.actions];

  for (const { label, href, icon, newTab } of actions) {
    const link = document.createElement('a');
    link.className = 'button-link';
    link.href = href;
    if (newTab) {
      link.target = '_blank';
      link.rel = 'noopener noreferrer';
    }
    if (href === project.mainLink) {
      link.classList.add('project-view');
      link.setAttribute('aria-label', 'View ' + project.name);
    }
    if (onCasePage && icon) {
      const symbol = document.createElement('span');
      symbol.className = 'material-symbols-outlined';
      symbol.setAttribute('aria-hidden', 'true');
      symbol.textContent = icon;
      link.append(symbol);
    }
    link.append(label);
    group.append(link);
  }
  return group;
}
