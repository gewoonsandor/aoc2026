{
  description = "Advent of Code";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { nixpkgs, ... }:
    let
      forAllSystems = f: nixpkgs.lib.genAttrs [ "x86_64-linux" "aarch64-linux" "aarch64-darwin" ]
        (system: f nixpkgs.legacyPackages.${system});
    in
    {
      devShells = forAllSystems (pkgs: {
        default = pkgs.mkShell {
          packages = [
            # aocd: `aocd` CLI to fetch input, `aocd <answer> --part a` / `from aocd import submit` to submit.
            # Token: AOC_SESSION env var or ~/.config/aocd/token
            (pkgs.python3.withPackages (ps: [ ps.advent-of-code-data ]))
            # ruff that never touches the one-liner files. Shadows the ruff Neovim
            # appends to PATH, so conform's format-on-save and the ruff LSP skip them.
            (pkgs.writeShellScriptBin "ruff" ''
              case "$1" in
                format|check|server)
                  cmd=$1; shift
                  exec ${pkgs.ruff}/bin/ruff "$cmd" --config "extend-exclude = ['oneline.py', 'oneliner.py']" "$@" ;;
              esac
              exec ${pkgs.ruff}/bin/ruff "$@"
            '')
          ];
        };
      });
    };
}
