package dev.sakurabloom.adventure.combat;

import net.minecraft.core.BlockPos;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.Shapes;
import net.minecraft.world.phys.shapes.VoxelShape;

final class InvocationAltar extends Block {
    static final double SURFACE_HEIGHT = 11.0 / 16.0;
    private static final VoxelShape SHAPE = Shapes.or(
        box(1, 0, 2, 15, 2, 14), box(2, 2, 3, 14, 3, 13),
        box(2, 3, 3, 5, 7, 6), box(11, 3, 3, 14, 7, 6),
        box(2, 3, 10, 5, 7, 13), box(11, 3, 10, 14, 7, 13),
        box(1, 7, 2, 15, 8, 14), box(0, 8, 1, 16, 10, 15),
        box(4, 10, 4, 12, 11, 12));

    InvocationAltar(Properties properties) {
        super(properties);
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext context) {
        return SHAPE;
    }
}
