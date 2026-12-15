# dotfiles

Meu rice pessoal: Arch Linux com Hyprland (configuração em Lua), Quickshell e cores geradas pelo
wallpaper com matugen.

## Instalar

A partir de um Arch já instalado, com um usuário no sudoers e internet:

```sh
sudo pacman -S --needed git
git clone <endereço deste repositório> ~/dotfiles
cd ~/dotfiles
sh install.sh --dry-run   # só mostra o que faria
sh install.sh
```

## Pastas

| Pasta | Conteúdo |
|---|---|
| `quickshell/` | barra, island, lançador, configurações e tela de bloqueio |
| `hypr/` | configuração do Hyprland |
| `rice/` | ajustes padrão, temas e o comando `rice` |
| `matugen/` | modelos de cores |
| `packages/` | listas de pacotes que o instalador usa |
| `tests/` | testes: `bash tests/run-all.sh` |
| `docs/` | atalhos (`atalhos.md`), hardware e manutenção |

Ajustes próprios ficam em `~/.config/rice/settings/`, por cima dos padrões versionados.
