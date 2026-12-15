-- Rice Shell defaults for Neovim 0.13 or newer.
vim.loader.enable()

require('rice.options')
require('rice.keymaps')
vim.cmd.colorscheme('rice')
require('rice.plugins')
require('rice.lsp')
