#!/bin/bash

# Common bash functions for specify scripts

get_repo_root() {
    if command -v git >/dev/null 2>&1 && git rev-parse --show-toplevel >/dev/null 2>&1; then
        git rev-parse --show-toplevel
    else
        # Fall back to script location for non-git repos
        dirname "$(dirname "$(dirname "${BASH_SOURCE[0]}")")"
    fi
}

get_current_branch() {
    # First check if SPECIFY_FEATURE environment variable is set
    if [ -n "$SPECIFY_FEATURE" ]; then
        echo "$SPECIFY_FEATURE"
        return
    fi

    # Then check git if available
    if command -v git >/dev/null 2>&1 && git rev-parse --abbrev-ref HEAD >/dev/null 2>&1; then
        git rev-parse --abbrev-ref HEAD
        return
    fi

    # For non-git repos, try to find the latest feature directory
    repo_root=$(get_repo_root)
    specs_dir="$repo_root/specs"

    if [ -d "$specs_dir" ]; then
        latest_feature=""
        highest=0

        for dir in "$specs_dir"/*; do
            if [ -d "$dir" ]; then
                dir_name=$(basename "$dir")
                if [[ $dir_name =~ ^([0-9]+)- ]]; then
                    num=${BASH_REMATCH[1]}
                    if [ "$num" -gt "$highest" ]; then
                        highest=$num
                        latest_feature=$dir_name
                    fi
                fi
            fi
        done

        if [ -n "$latest_feature" ]; then
            echo "$latest_feature"
            return
        fi
    fi

    # Final fallback
    echo "main"
}

test_has_git() {
    if command -v git >/dev/null 2>&1 && git rev-parse --show-toplevel >/dev/null 2>&1; then
        echo "true"
    else
        echo "false"
    fi
}

test_feature_branch() {
    local branch=$1
    local has_git=$2

    # For non-git repos, we can't enforce branch naming but still provide output
    if [ "$has_git" = "false" ]; then
        echo "[specify] Warning: Git repository not detected; skipped branch validation" >&2
        echo "true"
        return
    fi

    if [[ ! $branch =~ ^[0-9]+- ]]; then
        echo "ERROR: Not on a feature branch. Current branch: $branch" >&2
        echo "Feature branches should be named like: 001-feature-name" >&2
        echo "false"
        return
    fi
    echo "true"
}

get_feature_dir() {
    local repo_root=$1
    local branch=$2
    echo "$repo_root/specs/$branch"
}

get_feature_paths_env() {
    local repo_root=$(get_repo_root)
    local current_branch=$(get_current_branch)
    local has_git=$(test_has_git)
    local feature_dir=$(get_feature_dir "$repo_root" "$current_branch")

    cat <<EOF
REPO_ROOT="$repo_root"
CURRENT_BRANCH="$current_branch"
HAS_GIT="$has_git"
FEATURE_DIR="$feature_dir"
FEATURE_SPEC="$feature_dir/spec.md"
IMPL_PLAN="$feature_dir/plan.md"
TASKS="$feature_dir/tasks.md"
RESEARCH="$feature_dir/research.md"
DATA_MODEL="$feature_dir/data-model.md"
QUICKSTART="$feature_dir/quickstart.md"
CONTRACTS_DIR="$feature_dir/contracts"
SPECS_DIR="$feature_dir"
BRANCH="$current_branch"
EOF
}