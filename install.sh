#!/bin/bash

# NFL Schedule CLI Installation Script

echo "Installing NFL Schedule CLI..."

# Make the script executable
chmod +x nfl_schedule.py

# Create a symbolic link in a user bin directory if it exists
if [ -d "$HOME/.local/bin" ]; then
    ln -sf "$(pwd)/nfl_schedule.py" "$HOME/.local/bin/nfl"
    echo "✓ Created symlink: nfl command available in \$HOME/.local/bin"
    echo "  Make sure \$HOME/.local/bin is in your PATH"
elif [ -d "/usr/local/bin" ] && [ -w "/usr/local/bin" ]; then
    sudo ln -sf "$(pwd)/nfl_schedule.py" "/usr/local/bin/nfl"
    echo "✓ Created symlink: nfl command available system-wide"
else
    echo "⚠ Could not create symlink. You can run the script directly:"
    echo "  ./nfl_schedule.py"
fi

echo ""
echo "Installation complete!"
echo ""
echo "Usage examples:"
echo "  ./nfl_schedule.py --help"
echo "  ./nfl_schedule.py --week 5"
echo "  ./nfl_schedule.py --team Cowboys"
echo "  ./nfl_schedule.py --list-teams"
echo ""
echo "If symlink was created, you can also use:"
echo "  nfl --help"
echo "  nfl --week 5"
echo "  nfl --team Cowboys"