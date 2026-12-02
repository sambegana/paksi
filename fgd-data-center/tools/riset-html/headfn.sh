head () 
{ 
    cat <<EOF
<title>$1</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&family=IBM+Plex+Mono:wght@400;500&display=swap">
EOF

    sed "s#/\* Layout: modul tiga hari.*\*/#/* Layout: modul tiga hari: $2 */#" l6style.css
    cat <<'EOF'
<style>
.st{font-family:var(--f-mono);font-size:.72rem;padding:1px 6px;border:1px solid var(--line);white-space:nowrap}
.st.k{background:var(--ok);color:var(--paper);border-color:var(--ok)}
blockquote{margin:0;border-left:4px solid var(--ink);padding:8px 16px;background:var(--surface);font-size:.95rem}
blockquote cite{display:block;font-size:.8rem;color:var(--muted);font-style:normal;margin-top:4px}
.flow{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px}
.flow div{border:2px solid var(--ink);background:var(--surface);padding:10px 12px;font-size:.9rem;display:flex;flex-direction:column;gap:4px}
.flow div b{font-family:var(--f-display);font-stretch:85%;font-size:1rem}
.flow div.core{background:var(--z-kuning)}
.para{background:var(--surface);border:2px solid var(--ink);padding:16px 18px;font-size:.98rem;display:flex;flex-direction:column;gap:10px}
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.cmp>div{border:2px solid var(--ink);padding:12px 14px;background:var(--surface);font-size:.92rem;display:flex;flex-direction:column;gap:6px}
.cmp>div.bad{border-style:dashed}
.cmp>div b.l{font-family:var(--f-mono);font-size:.75rem;text-transform:uppercase;letter-spacing:.04em}
@media (max-width:640px){.cmp{grid-template-columns:1fr}}
</style>
EOF

}
