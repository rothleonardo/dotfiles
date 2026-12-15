function fastfetch --description "Rice system summary; plain fastfetch when given arguments"
    if test (count $argv) -eq 0
        $HOME/.config/fastfetch/rice-fetch.py
    else
        command fastfetch $argv
    end
end
