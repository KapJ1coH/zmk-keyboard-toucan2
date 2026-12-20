#!/usr/bin/env nu

# Build flashable firmware for both Toucan2 Tim halves using the ZMK Docker image.
def main [
    --offline # Require a cached image and ZMK dependencies.
] {
    const repo = path self .
    let output = ($repo | path join '.build')
    let workspace = ($output | path join 'west')
    let module = ($workspace | path join 'toucan')
    let firmware = ($output | path join 'firmware')
    let stamp = ($workspace | path join 'manifest.sha256')
    let image = 'zmkfirmware/zmk-build-arm:stable'
    let manifest_hash = (open --raw ($repo | path join 'config' 'west.yml') | hash sha256)
    let cached = if ($stamp | path exists) {
        (open --raw $stamp | str trim) == $manifest_hash
    } else {
        false
    }

    if $offline and (not $cached) {
        error make { msg: 'ZMK dependencies are missing or the manifest changed. Run nu build.nu once with network access.' }
    }

    mkdir $workspace $module $firmware
    let docker_args = [
        '--rm'
        '--user' $"(^id -u | str trim):(^id -g | str trim)"
        '-e' 'HOME=/work'
        '-v' $"($workspace):/work:Z"
        '-w' '/work'
    ]

    cd $repo
    ^cp -a -- config $workspace
    if $env.LAST_EXIT_CODE != 0 { error make { msg: 'Could not stage the ZMK config.' } }
    ^cp -a -- config boards zephyr $module
    if $env.LAST_EXIT_CODE != 0 { error make { msg: 'Could not stage the Toucan shield.' } }

    if not $cached {
        print 'Downloading the ZMK build image and dependencies for this manifest.'
        ^docker run ...$docker_args $image sh -ec '
            if [ ! -f .west/config ]; then
                west init -l config
            fi
            # Fetch the modules used by the nRF52840, display, and ZMK Studio builds.
            west config manifest.project-filter -- "-.*,+zmk,+zephyr,+zmk-rgbled-widget,+zmk_driver_azoteq,+zmk-input-zoom,+nanopb,+zmk-studio-messages,+cmsis,+hal_nordic,+lvgl,+tinycrypt,+mbedtls,+picolibc,+segger"
            west update --fetch-opt=--filter=tree:0
            west zephyr-export
        '
        if $env.LAST_EXIT_CODE != 0 { error make { msg: 'Could not prepare the ZMK build cache.' } }
        $manifest_hash | save --force $stamp
    }

    ^docker run ...$docker_args --pull=never --network=none $image sh -ec '
        west build -s zmk/app -d build-left -b seeeduino_xiao_ble -S studio-rpc-usb-uart --cmake -- \
            -DZMK_CONFIG=/work/config -DZMK_EXTRA_MODULES=/work/toucan \
            "-DSHIELD=toucan_left rgbled_adapter nice_view_gem" -DCONFIG_ZMK_STUDIO=y
        west build -s zmk/app -d build-right -b seeeduino_xiao_ble --cmake -- \
            -DZMK_CONFIG=/work/config -DZMK_EXTRA_MODULES=/work/toucan \
            "-DSHIELD=toucan_right rgbled_adapter"
    '
    if $env.LAST_EXIT_CODE != 0 { error make { msg: 'Toucan firmware build failed.' } }

    for side in [left right] {
        let uf2 = ($workspace | path join $"build-($side)" 'zephyr' 'zmk.uf2')
        let destination = ($firmware | path join $"toucan2-tim-($side).uf2")
        cp --force $uf2 $destination
        print $destination
    }
}
