package dev.sakurabloom.adventure.combat;

import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.DustParticleOptions;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import org.joml.Vector3f;

/** Four lamp trails converge, wind upward, and open into a blossom around the guardian. */
final class Invocation {
    static final int DURATION = 64;
    private static final DustParticleOptions GOLD = dust(0xffe3a1, .85f);
    private static final DustParticleOptions AMBER = dust(0xffbe64, 1.15f);
    private static final DustParticleOptions AQUA = dust(0x97dfdb, 1.15f);
    private static final DustParticleOptions CORAL = dust(0xff8991, 1.15f);
    private static final DustParticleOptions LILAC = dust(0xc4a7ed, 1.15f);

    private Invocation() {}

    private static DustParticleOptions dust(int rgb, float size) {
        return new DustParticleOptions(new Vector3f((rgb >> 16) / 255f,
            ((rgb >> 8) & 255) / 255f, (rgb & 255) / 255f), size);
    }

    static void animate(ServerLevel level, BlockPos altar, Sanctum theme, int age) {
        if (age % 2 != 0) return;
        var color = switch (theme) {
            case LANTERN -> AMBER;
            case MOONLIT -> AQUA;
            case VERMILION -> CORAL;
            case ASHEN -> LILAC;
        };
        double x = altar.getX() + .5, z = altar.getZ() + .5;
        double y = altar.getY() + InvocationAltar.SURFACE_HEIGHT + 1.0 / 16.0;
        if (age == DURATION) {
            for (int i = 0; i < 40; i++) {
                double angle = i * Math.PI / 20;
                double radius = 1.45 + .38 * Math.cos(5 * angle);
                level.sendParticles(color, x + radius * Math.cos(angle), y + .45, z + radius * Math.sin(angle), 1, 0, 0, 0, 0);
            }
            level.sendParticles(ParticleTypes.CHERRY_LEAVES, x, y + 2.2, z, 18, .8, .65, .8, .02);
            return;
        }
        boolean gathering = age < 26;
        double progress = gathering ? age / 26.0 : (age - 26) / (double)(DURATION - 26);
        double radius = gathering ? 2 - 1.65 * progress : .35 + .65 * Math.sin(progress * Math.PI);
        double twist = gathering ? .75 * progress : .75 + progress * Math.PI * 2;
        double height = gathering ? .28 * Math.sin(progress * Math.PI) : 3.0 * progress;
        for (int arm = 0; arm < 4; arm++) {
            double angle = arm * Math.PI / 2 + twist;
            double px = x + radius * Math.cos(angle), pz = z + radius * Math.sin(angle);
            level.sendParticles(arm % 2 == 0 ? color : GOLD, px, y + height, pz, 2, .024, .035, .024, 0);
            // A single luminous leading point stays legible against pale wood and unlit arenas.
            if (age % 4 == 0 && arm == (age / 4) % 4)
                level.sendParticles(ParticleTypes.END_ROD, px, y + height, pz, 1, 0, 0, 0, .008);
        }
    }
}
