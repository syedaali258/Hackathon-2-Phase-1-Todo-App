#!/bin/bash

# Setup implementation plan for a feature
set -e

JSON_OUTPUT=false
SHOW_HELP=false

while [[ $# -gt 0 ]]; do
    case $1 in
        -Json)
            JSON_OUTPUT=true
            shift
            ;;
        -Help)
            SHOW_HELP=true
            shift
            ;;
        *)
            echo "Unknown option: $1"
            exit 1
            ;;
    esac
done

if [ "$SHOW_HELP" = true ]; then
    echo "Usage: ./setup-plan.sh [-Json] [-Help]"
    echo "  -Json     Output results in JSON format"
    echo "  -Help     Show this help message"
    exit 0
fi

# Source common functions
source "$(dirname "${BASH_SOURCE[0]}")/common.sh" 2>/dev/null || {
    echo "common.sh not found. Please create it first."
    exit 1
}

# Get all paths and variables from common functions
eval "$(get_feature_paths_env)"

# Check if we're on a proper feature branch (only for git repos)
if ! test_feature_branch "$CURRENT_BRANCH" "$HAS_GIT"; then
    exit 1
fi

# Ensure the feature directory exists
mkdir -p "$FEATURE_DIR"

# Copy plan template if it exists, otherwise note it or create empty file
template="$REPO_ROOT/.specify/templates/plan-template.md"
if [ -f "$template" ]; then
    cp "$template" "$IMPL_PLAN"
    echo "Copied plan template to $IMPL_PLAN"
else
    echo "Plan template not found at $template"
    # Create a basic plan file if template doesn't exist
    touch "$IMPL_PLAN"
fi

# Output results
if [ "$JSON_OUTPUT" = true ]; then
    cat <<EOF
{"FEATURE_SPEC":"$FEATURE_SPEC","IMPL_PLAN":"$IMPL_PLAN","SPECS_DIR":"$SPECS_DIR","BRANCH":"$BRANCH","HAS_GIT":"$HAS_GIT"}
EOF
else
    echo "FEATURE_SPEC: $FEATURE_SPEC"
    echo "IMPL_PLAN: $IMPL_PLAN"
    echo "SPECS_DIR: $SPECS_DIR"
    echo "BRANCH: $BRANCH"
    echo "HAS_GIT: $HAS_GIT"
fi