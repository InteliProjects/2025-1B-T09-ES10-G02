{
  description = "Python math operations with tests";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs = { self, nixpkgs, flake-utils }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = nixpkgs.legacyPackages.${system};
        python = pkgs.python310;
        pythonEnv = python.withPackages (ps: with ps; [
          pytest
          pytest-cov
        ]);
      in
      {
        devShells.default = pkgs.mkShell {
          buildInputs = [
            pythonEnv
            pkgs.pre-commit
          ];

          shellHook = ''
            echo "Python development environment activated"
            echo "Run 'python -m pytest' to run tests"
            echo "Run 'python src/main.py' to run the application"
          '';
        };

        packages = {
          default = pkgs.stdenv.mkDerivation {
            name = "python-math-app";
            src = ./.;
            buildInputs = [ pythonEnv ];
            buildPhase = ''
              mkdir -p $out/bin
              cp -r src $out/
              chmod +x $out/src/main.py
              echo '#!/usr/bin/env bash' > $out/bin/math-app
              echo 'exec ${pythonEnv}/bin/python $out/src/main.py "$@"' >> $out/bin/math-app
              chmod +x $out/bin/math-app
            '';
            installPhase = "true"; # We've already installed in buildPhase
          };
        };

        apps.default = flake-utils.lib.mkApp {
          drv = self.packages.${system}.default;
          name = "math-app";
          exePath = "/bin/math-app";
        };

        checks = {
          pytest = pkgs.stdenv.mkDerivation {
            name = "python-tests";
            src = ./.;
            buildInputs = [ pythonEnv ];
            buildPhase = ''
              cd $src
              ${pythonEnv}/bin/pytest src/tests/
            '';
            installPhase = ''
              mkdir -p $out
              echo "Tests passed" > $out/result
            '';
          };
        };
      }
    );
} 