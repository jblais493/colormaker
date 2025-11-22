{
  description = "Python environment to run color swatches script";

  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs/nixos-25.05";
  };

  outputs =
    { self, nixpkgs, ... }:
    let
      system = "x86_64-linux";
      pkgs = nixpkgs.legacyPackages.${system};
    in
    {
      devShells.${system}.default = pkgs.mkShell {
        buildInputs = with pkgs; [
          python3
          python3Packages.pillow
        ];

        shellHook = ''
          echo "Python environment for color swatches script activated."
          echo "To run the script, use: python3 color_swatches.py"
        '';
      };
    };
}
