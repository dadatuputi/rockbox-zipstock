/* Prints, as Python assignments, the Rockbox numbers tools/keyremap.py
 * writes into keyremap.kmf, from the headers of the Rockbox source CI
 * checks against. CI compiles it with that build's own flags and compares
 * the output with the script's constants, so a renumbering upstream fails
 * the check instead of shipping a file Rockbox refuses ("key remap failed"). */
#include <stdio.h>
#include "config.h"
#include "action.h"
#include "button.h"
#include "core_keymap.h"

int main(void)
{
    printf("ACTION_STD_CANCEL = %d\n", ACTION_STD_CANCEL);
    printf("ACTION_STD_MENU = %d\n", ACTION_STD_MENU);
    printf("LAST_ACTION_PLACEHOLDER = %d\n", LAST_ACTION_PLACEHOLDER);
    printf("CONTEXT_STD = %d\n", CONTEXT_STD);
    printf("CONTEXT_TREE = %d\n", CONTEXT_TREE);
    printf("CONTEXT_MAINMENU = %d\n", CONTEXT_MAINMENU);
    printf("CONTEXT_LIST = %d\n", CONTEXT_LIST);
    printf("CONTEXT_REMAPPED = %d\n", CONTEXT_REMAPPED);
    printf("KEYREMAP_VERSION = %d\n", KEYREMAP_VERSION);
    printf("BUTTON_HOME = %d\n", BUTTON_HOME);
    printf("BUTTON_REL = %d\n", BUTTON_REL);
    printf("BUTTON_REPEAT = %d\n", BUTTON_REPEAT);
    printf("TARGET_ID = %d\n", TARGET_ID);
    return 0;
}
